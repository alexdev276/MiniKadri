import re
from datetime import date
from html import escape

from PySide6.QtCore import QIODevice, QMarginsF, QSaveFile, QSizeF
from PySide6.QtGui import QFont, QPageLayout, QPageSize, QPdfWriter, QTextDocument, QTextOption
from PySide6.QtWidgets import QDialog, QFileDialog, QMessageBox


forms = {
    "hiring": ("Т-1", "0301001", "О приёме работника на работу"),
    "dismissal": ("Т-8", "0301006", "О прекращении (расторжении) трудового договора с работником"),
    "vacation": ("Т-6", "0301005", "О предоставлении отпуска работнику"),
    "trip": ("Т-9", "0301026", "О направлении работника в командировку"),
}


def pdf_text(value):
    return escape(str(value) if value is not None else "").replace("\n", "<br />")


def date_text(value):
    if isinstance(value, str):
        try:
            value = date.fromisoformat(value)
        except ValueError:
            return ""
    return value.strftime("%d.%m.%Y") if value is not None else ""


def pdf_table(rows, widths, headers=()):
    parts = ['<table border="1" cellspacing="0" cellpadding="6" width="100%" '
             'style="border-collapse: collapse; border-color: #9da3aa;">']
    if headers:
        parts.append("<thead><tr>")
        for header, width in zip(headers, widths):
            parts.append(f'<th width="{width}%" bgcolor="#edf0f3">{pdf_text(header)}</th>')
        parts.append("</tr></thead>")
    for row in rows:
        parts.append("<tr>")
        for value, width in zip(row, widths):
            parts.append(f'<td width="{width}%">{pdf_text(value) or "&nbsp;"}</td>')
        parts.append("</tr>")
    parts.append("</table>")
    return "".join(parts)


def order_fields(order):
    code = order["type_code"]
    details = order["details"]
    start = date_text(order["date_from"])
    end = date_text(order["date_to"])
    period = f"с {start} по {end}"
    if code == "hiring":
        return [
            ("Принять на работу", period),
            ("Условия приёма на работу", ""),
            ("Тарифная ставка (оклад), руб.", details.get("salary")),
            ("Надбавка, руб.", details.get("allowance")),
            ("Испытательный срок", ""),
            ("Трудовой договор №", details.get("contract_number")),
            ("Дата трудового договора", date_text(details.get("contract_date"))),
            ("Примечание", order["note"]),
        ]
    if code == "dismissal":
        return [
            ("Прекратить действие трудового договора №", details.get("contract_number")),
            ("Дата трудового договора", date_text(details.get("contract_date"))),
            ("Дата увольнения", start),
            ("Основание увольнения", details.get("reason")),
            ("Основание (документ, номер, дата)", ""),
            ("Примечание", order["note"]),
        ]
    if code == "vacation":
        kind = details.get("vacation_kind")
        kind_name = "Единоразовый" if kind == "one_time" else details.get("other_vacation_kind") or "Другой"
        work_from = date_text(details.get("work_from"))
        work_to = date_text(details.get("work_to"))
        leave = f'{details["days"]} календ. дн., {period}'
        return [
            ("Период работы", f"с {work_from} по {work_to}"),
            ("А. Ежегодный оплачиваемый отпуск", leave if kind == "annual" else ""),
            ("Б. Другой отпуск", f"{kind_name}, {leave}" if kind != "annual" else ""),
            ("В. Всего отпуска", leave),
        ]
    return [
        ("Место назначения", details.get("destination")),
        ("Срок, календарных дней", details.get("days")),
        ("Период командировки", period),
        ("Цель", details.get("purpose")),
        ("Источник финансирования", details.get("funding")),
        ("Основание (документ, номер, дата)", details.get("reason")),
    ]


def choose_pdf_file(obj, filename):
    dialog = QFileDialog(obj, "Сохранить PDF")
    dialog.setAcceptMode(QFileDialog.AcceptMode.AcceptSave)
    dialog.setFileMode(QFileDialog.FileMode.AnyFile)
    dialog.setNameFilter("Документы PDF (*.pdf)")
    dialog.setDefaultSuffix("pdf")
    dialog.selectFile(filename)
    if dialog.exec() == QDialog.DialogCode.Accepted:
        return dialog.selectedFiles()[0]


def write_pdf(output, title, html):
    writer = QPdfWriter(output)
    writer.setTitle(title)
    writer.setCreator("Миникадры")
    writer.setResolution(72)
    writer.setPageSize(QPageSize(QPageSize.PageSizeId.A4))
    writer.setPageMargins(QMarginsF(16, 16, 16, 16), QPageLayout.Unit.Millimeter)

    document = QTextDocument()
    document.documentLayout().setPaintDevice(writer)
    font = QFont()
    font.setFamilies(["Arial", "Liberation Sans", "DejaVu Sans"])
    font.setPointSize(10)
    document.setDefaultFont(font)
    document.setDocumentMargin(0)
    options = QTextOption()
    options.setWrapMode(QTextOption.WrapMode.WrapAtWordBoundaryOrAnywhere)
    document.setDefaultTextOption(options)
    document.setPageSize(QSizeF(writer.pageLayout().paintRectPoints().size()))
    document.setHtml(html)
    document.print_(writer)
    del document
    del writer


def save_pdf(obj, filename, title, html):
    path = choose_pdf_file(obj, filename)
    if not path:
        return
    output = QSaveFile(path)
    if not output.open(QIODevice.OpenModeFlag.WriteOnly):
        QMessageBox.warning(obj, "PDF", "Не удалось открыть выбранный файл для записи.")
        return

    try:
        write_pdf(output, title, html)
    except RuntimeError:
        output.cancelWriting()
        QMessageBox.warning(obj, "PDF", "Не удалось сформировать PDF.")
        return
    if output.pos() <= 0:
        output.cancelWriting()
        QMessageBox.warning(obj, "PDF", "Не удалось сформировать PDF.")
        return
    if not output.commit():
        QMessageBox.warning(obj, "PDF", "Не удалось сохранить PDF в выбранную папку.")


def save_order_pdf(obj, order, settings):
    form, okud, title = forms[order["type_code"]]
    number = order["number"] or ""
    order_date = date_text(order["order_date"])
    safe_number = re.sub(r'[\\/:*?"<>|\x00-\x1f]', "_", number)[:64].strip()
    filename = f"Приказ {form} {safe_number} от {order_date}.pdf".replace("  ", " ")

    header = pdf_table(
        [(number, order_date)],
        (50, 50),
        ("Номер документа", "Дата составления"),
    )
    worker = pdf_table([
        ("Работник", order["employee_name"]),
        ("Табельный номер", ""),
        ("Подразделение", order["group_name"]),
        ("Должность", order["position_name"]),
    ], (38, 62))
    fields = pdf_table(order_fields(order), (38, 62))
    signatures = pdf_table([
        ("Руководитель организации", settings.get("director job"), "", settings.get("director fullname")),
        ("С приказом работник ознакомлен", "", "", ""),
    ], (33, 25, 16, 26), ("", "Должность", "Подпись", "ФИО / дата ознакомления"))
    html = f"""
        <p align="right" style="font-size: 9pt;">Форма {form}</p>
        <p><b>{pdf_text(settings.get("company name"))}</b></p>
        <p style="font-size: 9pt;">ОКУД {okud} &nbsp;&nbsp; ОКПО {pdf_text(settings.get("okpo"))}</p>
        <h1 align="center" style="font-size: 17pt;">ПРИКАЗ (распоряжение)</h1>
        <p align="center" style="font-size: 12pt;"><b>{title}</b></p>
        {header}
        <p style="font-size: 11pt;"><b>Сведения о работнике</b></p>
        {worker}
        <p style="font-size: 11pt;"><b>Реквизиты приказа</b></p>
        {fields}
        <p style="font-size: 11pt;"><b>Подписи</b></p>
        {signatures}
    """
    save_pdf(obj, filename, f"Приказ {form}. {title}", html)


def save_orders_register(obj, start, end, rows):
    start_text = date_text(start)
    end_text = date_text(end)
    table = pdf_table(rows, (16, 15, 30, 39), ("Дата", "Номер", "ФИО", "Тип приказа"))
    html = f"""
        <h1 style="font-size: 17pt;">Реестр приказов</h1>
        <p>Период с {start_text} по {end_text}</p>
        {table}
        <p><b>Всего приказов {len(rows)}</b></p>
    """
    save_pdf(obj, f"Реестр приказов {start_text} - {end_text}.pdf", "Реестр приказов", html)

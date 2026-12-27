from PySide6.QtCore import Qt
from PySide6.QtGui import QStandardItemModel, QStandardItem, QShortcut, QKeySequence
from PySide6.QtWidgets import QDialog, QMessageBox, QInputDialog
from firebird.driver import DatabaseError
from database import get_connection
from ui_directorygroups import Ui_Form as Ui_DirectoryGroups


def open_directory_groups(obj):
    dialog = QDialog(obj)
    ui_groups = Ui_DirectoryGroups()
    ui_groups.setupUi(dialog)
    dialog.setWindowTitle("Справочник групп")

    tree = ui_groups.treeView


    def reload_tree():
        tree_model = QStandardItemModel(tree)
        tree_model.setHorizontalHeaderLabels(["Группы и должности"])
        groups = {}
        with get_connection() as conn:
            with conn.cursor() as cursor:
                cursor.execute("select id, name from position_groups order by name")
                for g_id, name in cursor.fetchall():
                    group = QStandardItem(name)
                    group.setData(g_id, Qt.ItemDataRole.UserRole)
                    groups[g_id] = group
                    tree_model.appendRow(group)
                cursor.execute("select id, group_id, name from positions order by name")
                for position_id, g_id, name in cursor.fetchall():
                    position = QStandardItem(name)
                    position.setData(position_id, Qt.ItemDataRole.UserRole)
                    groups[g_id].appendRow(position)
        tree.setModel(tree_model)

    def selected_group():
        index = tree.currentIndex()
        if not index.isValid() or index.parent().isValid():
            QMessageBox.information(dialog, "Справочник групп", "Выберите строку группы.")
            return None
        return index

    def save_change(sql, params):
        with get_connection() as conn:
            with conn.cursor() as cursor:
                cursor.execute(sql, params)
            conn.commit()
    reload_tree()

    def add_group(initial=""):
        name, ok = QInputDialog.getText(
            dialog, "Новая группа", "Название группы", text=initial
        )
        name = name.strip()
        if ok and name:
            save_change("INSERT INTO position_groups (name) VALUES (?)", (name,))
        reload_tree()

    def copy_group():
        index = selected_group()
        if index is not None:
            add_group(f"{index.data()} — копия")

    def change_group():
        index = selected_group()
        if index is None:
            return

        name, ok = QInputDialog.getText(
            dialog, "Изменить группу", "Название группы", text=index.data()
        )
        name = name.strip()

        if ok and name:
            group_id = index.data(Qt.ItemDataRole.UserRole)
            save_change(
                "UPDATE position_groups SET name = ? WHERE id = ?",
                (name, group_id),
            )
        reload_tree()

    def delete_item():
        index = tree.currentIndex()
        if not index.isValid() or not tree.selectionModel().isSelected(index):
            QMessageBox.information(dialog, "Удаление", "Выберите группу или должность.")
            return

        parent = index.parent()
        is_position = parent.isValid()
        if not is_position and tree.model().hasChildren(index):
            QMessageBox.information(dialog, "Удаление", "В группе ещё есть должности.")
            return

        item_name = "должность" if is_position else "группу"
        answer = QMessageBox.question(
            dialog, "Удаление", f"Удалить {item_name} «{index.data()}»?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )
        if answer != QMessageBox.StandardButton.Yes:
            return

        item_id = index.data(Qt.ItemDataRole.UserRole)
        sql = "delete from positions where id = ?" if is_position else "delete from position_groups where id = ?"
        try:
            save_change(sql, (item_id,))
        except DatabaseError as error:
            message = "Не удалось удалить выбранную запись."
            if error.sqlstate and error.sqlstate.startswith("23"):
                message = (
                    "На эту должность назначены сотрудники."
                    if is_position else "В группе ещё есть должности."
                )
            QMessageBox.warning(dialog, "Удаление", message)
            return

        tree.model().removeRow(index.row(), parent)

    def add_item():
        if not tree.selectionModel().hasSelection():
            add_group()
            return

        index = tree.currentIndex()
        if index.parent().isValid():
            index = index.parent()
        group_id = index.data(Qt.ItemDataRole.UserRole)

        name, ok = QInputDialog.getText(
            dialog, "Новая должность", "Название должности"
        )
        name = name.strip()
        if ok and name:
            save_change(
                "INSERT INTO positions (group_id, name) VALUES (?, ?)",
                (group_id, name),
            )
        reload_tree()

    ui_groups.addButton.clicked.connect(lambda: add_item())
    ui_groups.copyButton.clicked.connect(copy_group)
    ui_groups.changebutton.clicked.connect(change_group)
    ui_groups.delButton.clicked.connect(delete_item)

    clear_selection = QShortcut(QKeySequence("Esc"), tree)
    clear_selection.setContext(Qt.ShortcutContext.WidgetShortcut)
    clear_selection.activated.connect(tree.clearSelection)

    ui_groups.quitButton.clicked.connect(dialog.reject)
    dialog.exec()

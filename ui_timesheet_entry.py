# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'timesheet_entry.ui'
##
## Created by: Qt User Interface Compiler version 6.10.3
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QAbstractButton, QApplication, QComboBox, QDialog,
    QDialogButtonBox, QDoubleSpinBox, QFormLayout, QLabel,
    QPlainTextEdit, QSizePolicy, QVBoxLayout, QWidget)

class Ui_TimesheetEntry(object):
    def setupUi(self, TimesheetEntry):
        if not TimesheetEntry.objectName():
            TimesheetEntry.setObjectName(u"TimesheetEntry")
        TimesheetEntry.setMinimumSize(QSize(400, 0))
        self.verticalLayout = QVBoxLayout(TimesheetEntry)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.employeeAndDate = QLabel(TimesheetEntry)
        self.employeeAndDate.setObjectName(u"employeeAndDate")
        self.employeeAndDate.setWordWrap(True)
        self.employeeAndDate.setTextFormat(Qt.TextFormat.PlainText)

        self.verticalLayout.addWidget(self.employeeAndDate)

        self.formLayout = QFormLayout()
        self.formLayout.setObjectName(u"formLayout")
        self.entryLabel = QLabel(TimesheetEntry)
        self.entryLabel.setObjectName(u"entryLabel")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.entryLabel)

        self.entry = QComboBox(TimesheetEntry)
        self.entry.setObjectName(u"entry")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.entry)

        self.statusLabel = QLabel(TimesheetEntry)
        self.statusLabel.setObjectName(u"statusLabel")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.statusLabel)

        self.status = QComboBox(TimesheetEntry)
        self.status.setObjectName(u"status")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.status)

        self.hoursLabel = QLabel(TimesheetEntry)
        self.hoursLabel.setObjectName(u"hoursLabel")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.hoursLabel)

        self.hours = QDoubleSpinBox(TimesheetEntry)
        self.hours.setObjectName(u"hours")
        self.hours.setMaximum(999.990000000000009)

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.hours)


        self.verticalLayout.addLayout(self.formLayout)

        self.noteLabel = QLabel(TimesheetEntry)
        self.noteLabel.setObjectName(u"noteLabel")

        self.verticalLayout.addWidget(self.noteLabel)

        self.note = QPlainTextEdit(TimesheetEntry)
        self.note.setObjectName(u"note")

        self.verticalLayout.addWidget(self.note)

        self.buttonBox = QDialogButtonBox(TimesheetEntry)
        self.buttonBox.setObjectName(u"buttonBox")
        self.buttonBox.setStandardButtons(QDialogButtonBox.StandardButton.Cancel|QDialogButtonBox.StandardButton.Ok)

        self.verticalLayout.addWidget(self.buttonBox)

#if QT_CONFIG(shortcut)
        self.noteLabel.setBuddy(self.note)
#endif // QT_CONFIG(shortcut)

        self.retranslateUi(TimesheetEntry)

        QMetaObject.connectSlotsByName(TimesheetEntry)
    # setupUi

    def retranslateUi(self, TimesheetEntry):
        self.entryLabel.setText(QCoreApplication.translate("TimesheetEntry", u"\u0417\u0430\u043f\u0438\u0441\u044c \u0434\u043d\u044f", None))
        self.statusLabel.setText(QCoreApplication.translate("TimesheetEntry", u"\u0421\u043e\u0441\u0442\u043e\u044f\u043d\u0438\u0435", None))
        self.hoursLabel.setText(QCoreApplication.translate("TimesheetEntry", u"\u041e\u0442\u0440\u0430\u0431\u043e\u0442\u0430\u043d\u043d\u044b\u0435 \u0447\u0430\u0441\u044b", None))
        self.noteLabel.setText(QCoreApplication.translate("TimesheetEntry", u"\u041f\u0440\u0438\u043c\u0435\u0447\u0430\u043d\u0438\u0435", None))
        pass
    # retranslateUi


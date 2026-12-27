# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'sprav_edit.ui'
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
from PySide6.QtWidgets import (QAbstractButton, QApplication, QDialog, QDialogButtonBox,
    QFormLayout, QLabel, QLineEdit, QPushButton,
    QSizePolicy, QVBoxLayout, QWidget)

class Ui_DirectoryEdit(object):
    def setupUi(self, DirectoryEdit):
        if not DirectoryEdit.objectName():
            DirectoryEdit.setObjectName(u"DirectoryEdit")
        DirectoryEdit.setMinimumSize(QSize(320, 0))
        self.verticalLayout = QVBoxLayout(DirectoryEdit)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.formLayout = QFormLayout()
        self.formLayout.setObjectName(u"formLayout")
        self.nameLabel = QLabel(DirectoryEdit)
        self.nameLabel.setObjectName(u"nameLabel")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.nameLabel)

        self.name = QLineEdit(DirectoryEdit)
        self.name.setObjectName(u"name")
        self.name.setMaxLength(100)

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.name)

        self.colorLabel = QLabel(DirectoryEdit)
        self.colorLabel.setObjectName(u"colorLabel")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.colorLabel)

        self.colorButton = QPushButton(DirectoryEdit)
        self.colorButton.setObjectName(u"colorButton")
        self.colorButton.setAutoDefault(False)

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.colorButton)


        self.verticalLayout.addLayout(self.formLayout)

        self.buttonBox = QDialogButtonBox(DirectoryEdit)
        self.buttonBox.setObjectName(u"buttonBox")
        self.buttonBox.setStandardButtons(QDialogButtonBox.StandardButton.Cancel|QDialogButtonBox.StandardButton.Ok)

        self.verticalLayout.addWidget(self.buttonBox)

#if QT_CONFIG(shortcut)
        self.nameLabel.setBuddy(self.name)
#endif // QT_CONFIG(shortcut)

        self.retranslateUi(DirectoryEdit)

        QMetaObject.connectSlotsByName(DirectoryEdit)
    # setupUi

    def retranslateUi(self, DirectoryEdit):
        self.nameLabel.setText(QCoreApplication.translate("DirectoryEdit", u"\u041d\u0430\u0437\u0432\u0430\u043d\u0438\u0435", None))
        self.colorLabel.setText(QCoreApplication.translate("DirectoryEdit", u"\u0426\u0432\u0435\u0442", None))
        self.colorButton.setText(QCoreApplication.translate("DirectoryEdit", u"\u0412\u044b\u0431\u0440\u0430\u0442\u044c \u0446\u0432\u0435\u0442", None))
        pass
    # retranslateUi


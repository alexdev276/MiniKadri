# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'employee.ui'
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
from PySide6.QtWidgets import (QApplication, QCheckBox, QComboBox, QDateEdit,
    QGraphicsView, QGridLayout, QHBoxLayout, QHeaderView,
    QLabel, QLineEdit, QListView, QPlainTextEdit,
    QPushButton, QSizePolicy, QSpacerItem, QTabWidget,
    QTableView, QToolButton, QVBoxLayout, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(843, 669)
        self.verticalLayout = QVBoxLayout(Form)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.verticalLayout_5 = QVBoxLayout()
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.label_4 = QLabel(Form)
        self.label_4.setObjectName(u"label_4")

        self.verticalLayout_5.addWidget(self.label_4)

        self.surname = QLineEdit(Form)
        self.surname.setObjectName(u"surname")

        self.verticalLayout_5.addWidget(self.surname)


        self.horizontalLayout.addLayout(self.verticalLayout_5)

        self.verticalLayout_4 = QVBoxLayout()
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.label_3 = QLabel(Form)
        self.label_3.setObjectName(u"label_3")

        self.verticalLayout_4.addWidget(self.label_3)

        self.name = QLineEdit(Form)
        self.name.setObjectName(u"name")

        self.verticalLayout_4.addWidget(self.name)


        self.horizontalLayout.addLayout(self.verticalLayout_4)

        self.verticalLayout_3 = QVBoxLayout()
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.label_2 = QLabel(Form)
        self.label_2.setObjectName(u"label_2")

        self.verticalLayout_3.addWidget(self.label_2)

        self.lastName = QLineEdit(Form)
        self.lastName.setObjectName(u"lastName")

        self.verticalLayout_3.addWidget(self.lastName)


        self.horizontalLayout.addLayout(self.verticalLayout_3)

        self.verticalLayout_2 = QVBoxLayout()
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.label = QLabel(Form)
        self.label.setObjectName(u"label")

        self.verticalLayout_2.addWidget(self.label)

        self.horizontalLayout_20 = QHBoxLayout()
        self.horizontalLayout_20.setObjectName(u"horizontalLayout_20")
        self.group = QComboBox(Form)
        self.group.setObjectName(u"group")

        self.horizontalLayout_20.addWidget(self.group)

        self.editGroups = QToolButton(Form)
        self.editGroups.setObjectName(u"editGroups")

        self.horizontalLayout_20.addWidget(self.editGroups)


        self.verticalLayout_2.addLayout(self.horizontalLayout_20)


        self.horizontalLayout.addLayout(self.verticalLayout_2)


        self.verticalLayout.addLayout(self.horizontalLayout)

        self.tabs = QTabWidget(Form)
        self.tabs.setObjectName(u"tabs")
        self.general = QWidget()
        self.general.setObjectName(u"general")
        self.verticalLayout_6 = QVBoxLayout(self.general)
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.verticalLayout_7 = QVBoxLayout()
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.label_6 = QLabel(self.general)
        self.label_6.setObjectName(u"label_6")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Maximum)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.label_6.sizePolicy().hasHeightForWidth())
        self.label_6.setSizePolicy(sizePolicy)

        self.verticalLayout_7.addWidget(self.label_6)

        self.horizontalLayout_4 = QHBoxLayout()
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.label_7 = QLabel(self.general)
        self.label_7.setObjectName(u"label_7")

        self.horizontalLayout_4.addWidget(self.label_7)

        self.group_2 = QComboBox(self.general)
        self.group_2.setObjectName(u"group_2")

        self.horizontalLayout_4.addWidget(self.group_2)

        self.openDirGroups = QToolButton(self.general)
        self.openDirGroups.setObjectName(u"openDirGroups")

        self.horizontalLayout_4.addWidget(self.openDirGroups)

        self.isDissmissed = QCheckBox(self.general)
        self.isDissmissed.setObjectName(u"isDissmissed")

        self.horizontalLayout_4.addWidget(self.isDissmissed)


        self.verticalLayout_7.addLayout(self.horizontalLayout_4)

        self.horizontalLayout_5 = QHBoxLayout()
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.label_8 = QLabel(self.general)
        self.label_8.setObjectName(u"label_8")

        self.horizontalLayout_5.addWidget(self.label_8)

        self.dateEdit = QDateEdit(self.general)
        self.dateEdit.setObjectName(u"dateEdit")

        self.horizontalLayout_5.addWidget(self.dateEdit)

        self.horizontalSpacer_2 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_5.addItem(self.horizontalSpacer_2)

        self.label_9 = QLabel(self.general)
        self.label_9.setObjectName(u"label_9")

        self.horizontalLayout_5.addWidget(self.label_9)

        self.INN = QLineEdit(self.general)
        self.INN.setObjectName(u"INN")

        self.horizontalLayout_5.addWidget(self.INN)


        self.verticalLayout_7.addLayout(self.horizontalLayout_5)

        self.horizontalLayout_6 = QHBoxLayout()
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.label_10 = QLabel(self.general)
        self.label_10.setObjectName(u"label_10")

        self.horizontalLayout_6.addWidget(self.label_10)

        self.tabel = QLineEdit(self.general)
        self.tabel.setObjectName(u"tabel")

        self.horizontalLayout_6.addWidget(self.tabel)

        self.horizontalSpacer_3 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_6.addItem(self.horizontalSpacer_3)

        self.label_11 = QLabel(self.general)
        self.label_11.setObjectName(u"label_11")

        self.horizontalLayout_6.addWidget(self.label_11)

        self.regpff = QLineEdit(self.general)
        self.regpff.setObjectName(u"regpff")

        self.horizontalLayout_6.addWidget(self.regpff)


        self.verticalLayout_7.addLayout(self.horizontalLayout_6)

        self.label_12 = QLabel(self.general)
        self.label_12.setObjectName(u"label_12")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Maximum)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.label_12.sizePolicy().hasHeightForWidth())
        self.label_12.setSizePolicy(sizePolicy1)

        self.verticalLayout_7.addWidget(self.label_12)

        self.gridLayout_3 = QGridLayout()
        self.gridLayout_3.setObjectName(u"gridLayout_3")
        self.label_15 = QLabel(self.general)
        self.label_15.setObjectName(u"label_15")

        self.gridLayout_3.addWidget(self.label_15, 1, 0, 1, 1)

        self.label_14 = QLabel(self.general)
        self.label_14.setObjectName(u"label_14")

        self.gridLayout_3.addWidget(self.label_14, 0, 3, 1, 1)

        self.first = QLineEdit(self.general)
        self.first.setObjectName(u"first")

        self.gridLayout_3.addWidget(self.first, 0, 4, 1, 1)

        self.workPhone = QLineEdit(self.general)
        self.workPhone.setObjectName(u"workPhone")

        self.gridLayout_3.addWidget(self.workPhone, 0, 1, 1, 1)

        self.second = QLineEdit(self.general)
        self.second.setObjectName(u"second")

        self.gridLayout_3.addWidget(self.second, 1, 4, 1, 1)

        self.label_13 = QLabel(self.general)
        self.label_13.setObjectName(u"label_13")

        self.gridLayout_3.addWidget(self.label_13, 0, 0, 1, 1)

        self.label_16 = QLabel(self.general)
        self.label_16.setObjectName(u"label_16")

        self.gridLayout_3.addWidget(self.label_16, 1, 3, 1, 1)

        self.home = QLineEdit(self.general)
        self.home.setObjectName(u"home")

        self.gridLayout_3.addWidget(self.home, 1, 1, 1, 1)

        self.horizontalSpacer_4 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout_3.addItem(self.horizontalSpacer_4, 0, 2, 1, 1)


        self.verticalLayout_7.addLayout(self.gridLayout_3)


        self.horizontalLayout_3.addLayout(self.verticalLayout_7)

        self.verticalLayout_9 = QVBoxLayout()
        self.verticalLayout_9.setObjectName(u"verticalLayout_9")
        self.graphicsView = QGraphicsView(self.general)
        self.graphicsView.setObjectName(u"graphicsView")

        self.verticalLayout_9.addWidget(self.graphicsView)

        self.horizontalLayout_9 = QHBoxLayout()
        self.horizontalLayout_9.setObjectName(u"horizontalLayout_9")
        self.label_17 = QLabel(self.general)
        self.label_17.setObjectName(u"label_17")

        self.horizontalLayout_9.addWidget(self.label_17)

        self.changePhoto = QPushButton(self.general)
        self.changePhoto.setObjectName(u"changePhoto")

        self.horizontalLayout_9.addWidget(self.changePhoto)

        self.deletePhoto = QPushButton(self.general)
        self.deletePhoto.setObjectName(u"deletePhoto")

        self.horizontalLayout_9.addWidget(self.deletePhoto)


        self.verticalLayout_9.addLayout(self.horizontalLayout_9)


        self.horizontalLayout_3.addLayout(self.verticalLayout_9)


        self.verticalLayout_6.addLayout(self.horizontalLayout_3)

        self.label_18 = QLabel(self.general)
        self.label_18.setObjectName(u"label_18")

        self.verticalLayout_6.addWidget(self.label_18)

        self.plainTextEdit = QPlainTextEdit(self.general)
        self.plainTextEdit.setObjectName(u"plainTextEdit")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Minimum)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.plainTextEdit.sizePolicy().hasHeightForWidth())
        self.plainTextEdit.setSizePolicy(sizePolicy2)
        self.plainTextEdit.setMaximumSize(QSize(16777215, 100))

        self.verticalLayout_6.addWidget(self.plainTextEdit)

        self.tabs.addTab(self.general, "")
        self.passport = QWidget()
        self.passport.setObjectName(u"passport")
        self.verticalLayout_10 = QVBoxLayout(self.passport)
        self.verticalLayout_10.setObjectName(u"verticalLayout_10")
        self.label_19 = QLabel(self.passport)
        self.label_19.setObjectName(u"label_19")

        self.verticalLayout_10.addWidget(self.label_19)

        self.horizontalLayout_10 = QHBoxLayout()
        self.horizontalLayout_10.setObjectName(u"horizontalLayout_10")
        self.verticalLayout_12 = QVBoxLayout()
        self.verticalLayout_12.setObjectName(u"verticalLayout_12")
        self.label_20 = QLabel(self.passport)
        self.label_20.setObjectName(u"label_20")

        self.verticalLayout_12.addWidget(self.label_20)

        self.lineEdit = QLineEdit(self.passport)
        self.lineEdit.setObjectName(u"lineEdit")
        sizePolicy3 = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)
        sizePolicy3.setHorizontalStretch(0)
        sizePolicy3.setVerticalStretch(0)
        sizePolicy3.setHeightForWidth(self.lineEdit.sizePolicy().hasHeightForWidth())
        self.lineEdit.setSizePolicy(sizePolicy3)

        self.verticalLayout_12.addWidget(self.lineEdit)


        self.horizontalLayout_10.addLayout(self.verticalLayout_12)

        self.verticalLayout_14 = QVBoxLayout()
        self.verticalLayout_14.setObjectName(u"verticalLayout_14")
        self.label_21 = QLabel(self.passport)
        self.label_21.setObjectName(u"label_21")

        self.verticalLayout_14.addWidget(self.label_21)

        self.lineEdit_2 = QLineEdit(self.passport)
        self.lineEdit_2.setObjectName(u"lineEdit_2")
        sizePolicy3.setHeightForWidth(self.lineEdit_2.sizePolicy().hasHeightForWidth())
        self.lineEdit_2.setSizePolicy(sizePolicy3)

        self.verticalLayout_14.addWidget(self.lineEdit_2)


        self.horizontalLayout_10.addLayout(self.verticalLayout_14)

        self.verticalLayout_15 = QVBoxLayout()
        self.verticalLayout_15.setObjectName(u"verticalLayout_15")
        self.label_22 = QLabel(self.passport)
        self.label_22.setObjectName(u"label_22")

        self.verticalLayout_15.addWidget(self.label_22)

        self.dateEdit_3 = QDateEdit(self.passport)
        self.dateEdit_3.setObjectName(u"dateEdit_3")

        self.verticalLayout_15.addWidget(self.dateEdit_3)


        self.horizontalLayout_10.addLayout(self.verticalLayout_15)

        self.verticalLayout_16 = QVBoxLayout()
        self.verticalLayout_16.setObjectName(u"verticalLayout_16")
        self.label_23 = QLabel(self.passport)
        self.label_23.setObjectName(u"label_23")

        self.verticalLayout_16.addWidget(self.label_23)

        self.lineEdit_4 = QLineEdit(self.passport)
        self.lineEdit_4.setObjectName(u"lineEdit_4")

        self.verticalLayout_16.addWidget(self.lineEdit_4)


        self.horizontalLayout_10.addLayout(self.verticalLayout_16)

        self.verticalLayout_17 = QVBoxLayout()
        self.verticalLayout_17.setObjectName(u"verticalLayout_17")
        self.label_24 = QLabel(self.passport)
        self.label_24.setObjectName(u"label_24")

        self.verticalLayout_17.addWidget(self.label_24)

        self.lineEdit_5 = QLineEdit(self.passport)
        self.lineEdit_5.setObjectName(u"lineEdit_5")

        self.verticalLayout_17.addWidget(self.lineEdit_5)


        self.horizontalLayout_10.addLayout(self.verticalLayout_17)


        self.verticalLayout_10.addLayout(self.horizontalLayout_10)

        self.horizontalLayout_12 = QHBoxLayout()
        self.horizontalLayout_12.setObjectName(u"horizontalLayout_12")
        self.verticalLayout_18 = QVBoxLayout()
        self.verticalLayout_18.setObjectName(u"verticalLayout_18")
        self.label_25 = QLabel(self.passport)
        self.label_25.setObjectName(u"label_25")

        self.verticalLayout_18.addWidget(self.label_25)

        self.dateEdit_2 = QDateEdit(self.passport)
        self.dateEdit_2.setObjectName(u"dateEdit_2")

        self.verticalLayout_18.addWidget(self.dateEdit_2)


        self.horizontalLayout_12.addLayout(self.verticalLayout_18)

        self.verticalLayout_19 = QVBoxLayout()
        self.verticalLayout_19.setObjectName(u"verticalLayout_19")
        self.label_26 = QLabel(self.passport)
        self.label_26.setObjectName(u"label_26")

        self.verticalLayout_19.addWidget(self.label_26)

        self.lineEdit_7 = QLineEdit(self.passport)
        self.lineEdit_7.setObjectName(u"lineEdit_7")

        self.verticalLayout_19.addWidget(self.lineEdit_7)


        self.horizontalLayout_12.addLayout(self.verticalLayout_19)


        self.verticalLayout_10.addLayout(self.horizontalLayout_12)

        self.label_27 = QLabel(self.passport)
        self.label_27.setObjectName(u"label_27")

        self.verticalLayout_10.addWidget(self.label_27)

        self.horizontalLayout_13 = QHBoxLayout()
        self.horizontalLayout_13.setObjectName(u"horizontalLayout_13")
        self.verticalLayout_20 = QVBoxLayout()
        self.verticalLayout_20.setObjectName(u"verticalLayout_20")
        self.label_28 = QLabel(self.passport)
        self.label_28.setObjectName(u"label_28")

        self.verticalLayout_20.addWidget(self.label_28)

        self.lineEdit_3 = QLineEdit(self.passport)
        self.lineEdit_3.setObjectName(u"lineEdit_3")
        sizePolicy4 = QSizePolicy(QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Fixed)
        sizePolicy4.setHorizontalStretch(0)
        sizePolicy4.setVerticalStretch(0)
        sizePolicy4.setHeightForWidth(self.lineEdit_3.sizePolicy().hasHeightForWidth())
        self.lineEdit_3.setSizePolicy(sizePolicy4)

        self.verticalLayout_20.addWidget(self.lineEdit_3)


        self.horizontalLayout_13.addLayout(self.verticalLayout_20)

        self.verticalLayout_21 = QVBoxLayout()
        self.verticalLayout_21.setObjectName(u"verticalLayout_21")
        self.label_29 = QLabel(self.passport)
        self.label_29.setObjectName(u"label_29")

        self.verticalLayout_21.addWidget(self.label_29)

        self.lineEdit_6 = QLineEdit(self.passport)
        self.lineEdit_6.setObjectName(u"lineEdit_6")

        self.verticalLayout_21.addWidget(self.lineEdit_6)


        self.horizontalLayout_13.addLayout(self.verticalLayout_21)


        self.verticalLayout_10.addLayout(self.horizontalLayout_13)

        self.horizontalLayout_14 = QHBoxLayout()
        self.horizontalLayout_14.setObjectName(u"horizontalLayout_14")
        self.verticalLayout_22 = QVBoxLayout()
        self.verticalLayout_22.setObjectName(u"verticalLayout_22")
        self.label_30 = QLabel(self.passport)
        self.label_30.setObjectName(u"label_30")

        self.verticalLayout_22.addWidget(self.label_30)

        self.lineEdit_8 = QLineEdit(self.passport)
        self.lineEdit_8.setObjectName(u"lineEdit_8")

        self.verticalLayout_22.addWidget(self.lineEdit_8)


        self.horizontalLayout_14.addLayout(self.verticalLayout_22)

        self.verticalLayout_23 = QVBoxLayout()
        self.verticalLayout_23.setObjectName(u"verticalLayout_23")
        self.label_31 = QLabel(self.passport)
        self.label_31.setObjectName(u"label_31")

        self.verticalLayout_23.addWidget(self.label_31)

        self.lineEdit_9 = QLineEdit(self.passport)
        self.lineEdit_9.setObjectName(u"lineEdit_9")
        sizePolicy4.setHeightForWidth(self.lineEdit_9.sizePolicy().hasHeightForWidth())
        self.lineEdit_9.setSizePolicy(sizePolicy4)

        self.verticalLayout_23.addWidget(self.lineEdit_9)


        self.horizontalLayout_14.addLayout(self.verticalLayout_23)

        self.verticalLayout_24 = QVBoxLayout()
        self.verticalLayout_24.setObjectName(u"verticalLayout_24")
        self.label_32 = QLabel(self.passport)
        self.label_32.setObjectName(u"label_32")

        self.verticalLayout_24.addWidget(self.label_32)

        self.lineEdit_10 = QLineEdit(self.passport)
        self.lineEdit_10.setObjectName(u"lineEdit_10")
        sizePolicy3.setHeightForWidth(self.lineEdit_10.sizePolicy().hasHeightForWidth())
        self.lineEdit_10.setSizePolicy(sizePolicy3)

        self.verticalLayout_24.addWidget(self.lineEdit_10)


        self.horizontalLayout_14.addLayout(self.verticalLayout_24)

        self.verticalLayout_25 = QVBoxLayout()
        self.verticalLayout_25.setObjectName(u"verticalLayout_25")
        self.label_33 = QLabel(self.passport)
        self.label_33.setObjectName(u"label_33")

        self.verticalLayout_25.addWidget(self.label_33)

        self.lineEdit_11 = QLineEdit(self.passport)
        self.lineEdit_11.setObjectName(u"lineEdit_11")
        sizePolicy3.setHeightForWidth(self.lineEdit_11.sizePolicy().hasHeightForWidth())
        self.lineEdit_11.setSizePolicy(sizePolicy3)

        self.verticalLayout_25.addWidget(self.lineEdit_11)


        self.horizontalLayout_14.addLayout(self.verticalLayout_25)


        self.verticalLayout_10.addLayout(self.horizontalLayout_14)

        self.label_34 = QLabel(self.passport)
        self.label_34.setObjectName(u"label_34")

        self.verticalLayout_10.addWidget(self.label_34)

        self.horizontalLayout_15 = QHBoxLayout()
        self.horizontalLayout_15.setObjectName(u"horizontalLayout_15")
        self.verticalLayout_26 = QVBoxLayout()
        self.verticalLayout_26.setObjectName(u"verticalLayout_26")
        self.label_35 = QLabel(self.passport)
        self.label_35.setObjectName(u"label_35")

        self.verticalLayout_26.addWidget(self.label_35)

        self.lineEdit_12 = QLineEdit(self.passport)
        self.lineEdit_12.setObjectName(u"lineEdit_12")
        sizePolicy3.setHeightForWidth(self.lineEdit_12.sizePolicy().hasHeightForWidth())
        self.lineEdit_12.setSizePolicy(sizePolicy3)

        self.verticalLayout_26.addWidget(self.lineEdit_12)


        self.horizontalLayout_15.addLayout(self.verticalLayout_26)

        self.verticalLayout_27 = QVBoxLayout()
        self.verticalLayout_27.setObjectName(u"verticalLayout_27")
        self.label_36 = QLabel(self.passport)
        self.label_36.setObjectName(u"label_36")

        self.verticalLayout_27.addWidget(self.label_36)

        self.lineEdit_13 = QLineEdit(self.passport)
        self.lineEdit_13.setObjectName(u"lineEdit_13")

        self.verticalLayout_27.addWidget(self.lineEdit_13)


        self.horizontalLayout_15.addLayout(self.verticalLayout_27)


        self.verticalLayout_10.addLayout(self.horizontalLayout_15)

        self.horizontalLayout_17 = QHBoxLayout()
        self.horizontalLayout_17.setObjectName(u"horizontalLayout_17")
        self.verticalLayout_32 = QVBoxLayout()
        self.verticalLayout_32.setObjectName(u"verticalLayout_32")
        self.label_41 = QLabel(self.passport)
        self.label_41.setObjectName(u"label_41")

        self.verticalLayout_32.addWidget(self.label_41)

        self.lineEdit_18 = QLineEdit(self.passport)
        self.lineEdit_18.setObjectName(u"lineEdit_18")

        self.verticalLayout_32.addWidget(self.lineEdit_18)


        self.horizontalLayout_17.addLayout(self.verticalLayout_32)

        self.verticalLayout_33 = QVBoxLayout()
        self.verticalLayout_33.setObjectName(u"verticalLayout_33")
        self.label_42 = QLabel(self.passport)
        self.label_42.setObjectName(u"label_42")

        self.verticalLayout_33.addWidget(self.label_42)

        self.lineEdit_19 = QLineEdit(self.passport)
        self.lineEdit_19.setObjectName(u"lineEdit_19")
        sizePolicy3.setHeightForWidth(self.lineEdit_19.sizePolicy().hasHeightForWidth())
        self.lineEdit_19.setSizePolicy(sizePolicy3)

        self.verticalLayout_33.addWidget(self.lineEdit_19)


        self.horizontalLayout_17.addLayout(self.verticalLayout_33)

        self.verticalLayout_35 = QVBoxLayout()
        self.verticalLayout_35.setObjectName(u"verticalLayout_35")
        self.label_43 = QLabel(self.passport)
        self.label_43.setObjectName(u"label_43")

        self.verticalLayout_35.addWidget(self.label_43)

        self.lineEdit_20 = QLineEdit(self.passport)
        self.lineEdit_20.setObjectName(u"lineEdit_20")
        sizePolicy3.setHeightForWidth(self.lineEdit_20.sizePolicy().hasHeightForWidth())
        self.lineEdit_20.setSizePolicy(sizePolicy3)

        self.verticalLayout_35.addWidget(self.lineEdit_20)


        self.horizontalLayout_17.addLayout(self.verticalLayout_35)

        self.verticalLayout_37 = QVBoxLayout()
        self.verticalLayout_37.setObjectName(u"verticalLayout_37")
        self.label_44 = QLabel(self.passport)
        self.label_44.setObjectName(u"label_44")

        self.verticalLayout_37.addWidget(self.label_44)

        self.lineEdit_21 = QLineEdit(self.passport)
        self.lineEdit_21.setObjectName(u"lineEdit_21")
        sizePolicy3.setHeightForWidth(self.lineEdit_21.sizePolicy().hasHeightForWidth())
        self.lineEdit_21.setSizePolicy(sizePolicy3)

        self.verticalLayout_37.addWidget(self.lineEdit_21)


        self.horizontalLayout_17.addLayout(self.verticalLayout_37)


        self.verticalLayout_10.addLayout(self.horizontalLayout_17)

        self.horizontalLayout_18 = QHBoxLayout()
        self.horizontalLayout_18.setObjectName(u"horizontalLayout_18")
        self.label_45 = QLabel(self.passport)
        self.label_45.setObjectName(u"label_45")

        self.horizontalLayout_18.addWidget(self.label_45)

        self.dateEdit_4 = QDateEdit(self.passport)
        self.dateEdit_4.setObjectName(u"dateEdit_4")
        sizePolicy4.setHeightForWidth(self.dateEdit_4.sizePolicy().hasHeightForWidth())
        self.dateEdit_4.setSizePolicy(sizePolicy4)

        self.horizontalLayout_18.addWidget(self.dateEdit_4)

        self.horizontalSpacer_6 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_18.addItem(self.horizontalSpacer_6)


        self.verticalLayout_10.addLayout(self.horizontalLayout_18)

        self.tabs.addTab(self.passport, "")
        self.education = QWidget()
        self.education.setObjectName(u"education")
        self.verticalLayout_38 = QVBoxLayout(self.education)
        self.verticalLayout_38.setObjectName(u"verticalLayout_38")
        self.label_46 = QLabel(self.education)
        self.label_46.setObjectName(u"label_46")

        self.verticalLayout_38.addWidget(self.label_46)

        self.listView = QListView(self.education)
        self.listView.setObjectName(u"listView")

        self.verticalLayout_38.addWidget(self.listView)

        self.horizontalLayout_19 = QHBoxLayout()
        self.horizontalLayout_19.setObjectName(u"horizontalLayout_19")
        self.horizontalSpacer_7 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_19.addItem(self.horizontalSpacer_7)

        self.pushButton_3 = QPushButton(self.education)
        self.pushButton_3.setObjectName(u"pushButton_3")

        self.horizontalLayout_19.addWidget(self.pushButton_3)

        self.pushButton = QPushButton(self.education)
        self.pushButton.setObjectName(u"pushButton")

        self.horizontalLayout_19.addWidget(self.pushButton)


        self.verticalLayout_38.addLayout(self.horizontalLayout_19)

        self.label_47 = QLabel(self.education)
        self.label_47.setObjectName(u"label_47")

        self.verticalLayout_38.addWidget(self.label_47)

        self.tableView_2 = QTableView(self.education)
        self.tableView_2.setObjectName(u"tableView_2")

        self.verticalLayout_38.addWidget(self.tableView_2)

        self.tabs.addTab(self.education, "")
        self.military = QWidget()
        self.military.setObjectName(u"military")
        self.verticalLayout_39 = QVBoxLayout(self.military)
        self.verticalLayout_39.setObjectName(u"verticalLayout_39")
        self.label_48 = QLabel(self.military)
        self.label_48.setObjectName(u"label_48")

        self.verticalLayout_39.addWidget(self.label_48)

        self.gridLayout_2 = QGridLayout()
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.label_51 = QLabel(self.military)
        self.label_51.setObjectName(u"label_51")

        self.gridLayout_2.addWidget(self.label_51, 2, 0, 1, 1)

        self.label_53 = QLabel(self.military)
        self.label_53.setObjectName(u"label_53")

        self.gridLayout_2.addWidget(self.label_53, 3, 0, 1, 1)

        self.lineEdit_22 = QLineEdit(self.military)
        self.lineEdit_22.setObjectName(u"lineEdit_22")

        self.gridLayout_2.addWidget(self.lineEdit_22, 0, 1, 1, 1)

        self.label_49 = QLabel(self.military)
        self.label_49.setObjectName(u"label_49")

        self.gridLayout_2.addWidget(self.label_49, 0, 0, 1, 1)

        self.label_50 = QLabel(self.military)
        self.label_50.setObjectName(u"label_50")

        self.gridLayout_2.addWidget(self.label_50, 1, 0, 1, 1)

        self.label_52 = QLabel(self.military)
        self.label_52.setObjectName(u"label_52")

        self.gridLayout_2.addWidget(self.label_52, 4, 0, 1, 1)

        self.label_55 = QLabel(self.military)
        self.label_55.setObjectName(u"label_55")

        self.gridLayout_2.addWidget(self.label_55, 5, 0, 1, 1)

        self.lineEdit_23 = QLineEdit(self.military)
        self.lineEdit_23.setObjectName(u"lineEdit_23")

        self.gridLayout_2.addWidget(self.lineEdit_23, 1, 1, 1, 1)

        self.lineEdit_24 = QLineEdit(self.military)
        self.lineEdit_24.setObjectName(u"lineEdit_24")

        self.gridLayout_2.addWidget(self.lineEdit_24, 2, 1, 1, 1)

        self.lineEdit_25 = QLineEdit(self.military)
        self.lineEdit_25.setObjectName(u"lineEdit_25")

        self.gridLayout_2.addWidget(self.lineEdit_25, 3, 1, 1, 1)

        self.lineEdit_26 = QLineEdit(self.military)
        self.lineEdit_26.setObjectName(u"lineEdit_26")

        self.gridLayout_2.addWidget(self.lineEdit_26, 4, 1, 1, 1)

        self.lineEdit_27 = QLineEdit(self.military)
        self.lineEdit_27.setObjectName(u"lineEdit_27")

        self.gridLayout_2.addWidget(self.lineEdit_27, 5, 1, 1, 1)


        self.verticalLayout_39.addLayout(self.gridLayout_2)

        self.label_54 = QLabel(self.military)
        self.label_54.setObjectName(u"label_54")

        self.verticalLayout_39.addWidget(self.label_54)

        self.gridLayout = QGridLayout()
        self.gridLayout.setObjectName(u"gridLayout")
        self.label_57 = QLabel(self.military)
        self.label_57.setObjectName(u"label_57")

        self.gridLayout.addWidget(self.label_57, 1, 1, 1, 1)

        self.lineEdit_28 = QLineEdit(self.military)
        self.lineEdit_28.setObjectName(u"lineEdit_28")

        self.gridLayout.addWidget(self.lineEdit_28, 0, 2, 1, 1)

        self.label_56 = QLabel(self.military)
        self.label_56.setObjectName(u"label_56")

        self.gridLayout.addWidget(self.label_56, 0, 1, 1, 1)

        self.lineEdit_29 = QLineEdit(self.military)
        self.lineEdit_29.setObjectName(u"lineEdit_29")

        self.gridLayout.addWidget(self.lineEdit_29, 1, 2, 1, 1)

        self.horizontalSpacer_8 = QSpacerItem(5, 5, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout.addItem(self.horizontalSpacer_8, 0, 0, 1, 1)


        self.verticalLayout_39.addLayout(self.gridLayout)

        self.horizontalLayout_28 = QHBoxLayout()
        self.horizontalLayout_28.setObjectName(u"horizontalLayout_28")
        self.label_58 = QLabel(self.military)
        self.label_58.setObjectName(u"label_58")

        self.horizontalLayout_28.addWidget(self.label_58)

        self.lineEdit_30 = QLineEdit(self.military)
        self.lineEdit_30.setObjectName(u"lineEdit_30")

        self.horizontalLayout_28.addWidget(self.lineEdit_30)


        self.verticalLayout_39.addLayout(self.horizontalLayout_28)

        self.tabs.addTab(self.military, "")

        self.verticalLayout.addWidget(self.tabs)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.label_5 = QLabel(Form)
        self.label_5.setObjectName(u"label_5")

        self.horizontalLayout_2.addWidget(self.label_5)

        self.statuses = QComboBox(Form)
        self.statuses.setObjectName(u"statuses")

        self.horizontalLayout_2.addWidget(self.statuses)

        self.editStatuses = QToolButton(Form)
        self.editStatuses.setObjectName(u"editStatuses")

        self.horizontalLayout_2.addWidget(self.editStatuses)

        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_2.addItem(self.horizontalSpacer)

        self.okBtn = QPushButton(Form)
        self.okBtn.setObjectName(u"okBtn")

        self.horizontalLayout_2.addWidget(self.okBtn)

        self.discardBtn = QPushButton(Form)
        self.discardBtn.setObjectName(u"discardBtn")

        self.horizontalLayout_2.addWidget(self.discardBtn)


        self.verticalLayout.addLayout(self.horizontalLayout_2)


        self.retranslateUi(Form)

        self.tabs.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.label_4.setText(QCoreApplication.translate("Form", u"\u0424\u0430\u043c\u0438\u043b\u0438\u044f", None))
        self.label_3.setText(QCoreApplication.translate("Form", u"\u0418\u043c\u044f", None))
        self.label_2.setText(QCoreApplication.translate("Form", u"\u041e\u0442\u0447\u0435\u0441\u0442\u0432\u043e", None))
        self.label.setText(QCoreApplication.translate("Form", u"\u041f\u043e\u0434\u0440\u0430\u0437\u0434\u0435\u043b\u0435\u043d\u0438\u0435", None))
        self.editGroups.setText(QCoreApplication.translate("Form", u"...", None))
        self.label_6.setText(QCoreApplication.translate("Form", u"\u041e\u0441\u043d\u043e\u0432\u043d\u043e\u0435", None))
        self.label_7.setText(QCoreApplication.translate("Form", u"\u0414\u043e\u043b\u0436\u043d\u043e\u0441\u0442\u044c", None))
        self.openDirGroups.setText(QCoreApplication.translate("Form", u"<<", None))
        self.isDissmissed.setText(QCoreApplication.translate("Form", u"\u0423\u0432\u043e\u043b\u0435\u043d", None))
        self.label_8.setText(QCoreApplication.translate("Form", u"\u0414\u0430\u0442\u0430 \u043f\u0440\u0438\u0435\u043c\u0430 \u043d\u0430 \u0440\u0430\u0431\u043e\u0442\u0443", None))
        self.label_9.setText(QCoreApplication.translate("Form", u"\u0418\u041d\u041d", None))
        self.label_10.setText(QCoreApplication.translate("Form", u"\u0422\u0430\u0431\u0435\u043b\u044c\u043d\u044b\u0439 \u2116", None))
        self.label_11.setText(QCoreApplication.translate("Form", u"\u0420\u0435\u0433. \u2116 \u0432 \u041f\u0424\u0424", None))
        self.label_12.setText(QCoreApplication.translate("Form", u"\u0422\u0435\u043b\u0435\u0444\u043e\u043d\u044b", None))
        self.label_15.setText(QCoreApplication.translate("Form", u"\u0414\u043e\u043c\u0430\u0448\u043d\u0438\u0439", None))
        self.label_14.setText(QCoreApplication.translate("Form", u"\u0421\u043e\u0442\u043e\u0432\u044b\u0439 1", None))
        self.label_13.setText(QCoreApplication.translate("Form", u"\u0420\u0430\u0431\u043e\u0447\u0438\u0439", None))
        self.label_16.setText(QCoreApplication.translate("Form", u"\u0421\u043e\u0442\u043e\u0432\u044b\u0439 2", None))
        self.label_17.setText(QCoreApplication.translate("Form", u"\u0424\u043e\u0442\u043e\u0433\u0440\u0430\u0444\u0438\u044f", None))
        self.changePhoto.setText(QCoreApplication.translate("Form", u"...", None))
        self.deletePhoto.setText(QCoreApplication.translate("Form", u"\u0443\u0434\u0430\u043b\u0438\u0442\u044c", None))
        self.label_18.setText(QCoreApplication.translate("Form", u"\u0414\u043e\u043f\u043e\u043b\u043d\u0438\u0442\u0435\u043b\u044c\u043d\u0430\u044f \u0438\u043d\u0444\u043e\u0440\u043c\u0430\u0446\u0438\u044f", None))
        self.tabs.setTabText(self.tabs.indexOf(self.general), QCoreApplication.translate("Form", u"\u041e\u0441\u043d\u043e\u0432\u043d\u043e\u0435", None))
        self.label_19.setText(QCoreApplication.translate("Form", u"\u0423\u0434\u043e\u0441\u0442\u043e\u0432\u0435\u0440\u0435\u043d\u0438\u0435 \u043b\u0438\u0447\u043d\u043e\u0441\u0442\u0438", None))
        self.label_20.setText(QCoreApplication.translate("Form", u"\u0421\u0435\u0440\u0438\u044f", None))
        self.label_21.setText(QCoreApplication.translate("Form", u"\u041d\u043e\u043c\u0435\u0440", None))
        self.label_22.setText(QCoreApplication.translate("Form", u"\u0414\u0430\u0442\u0430 \u0440\u043e\u0436\u0434\u0435\u043d\u0438\u044f", None))
        self.label_23.setText(QCoreApplication.translate("Form", u"\u041c\u0435\u0441\u0442\u043e \u0420\u043e\u0436\u0434\u0435\u043d\u0438\u044f", None))
        self.label_24.setText(QCoreApplication.translate("Form", u"\u0422\u0438\u043f \u0434\u043e\u043a\u0443\u043c\u0435\u043d\u0442\u0430", None))
        self.label_25.setText(QCoreApplication.translate("Form", u"\u0414\u0430\u0442\u0430 \u0432\u044b\u0434\u0430\u0447\u0438", None))
        self.label_26.setText(QCoreApplication.translate("Form", u"\u041a\u0435\u043c \u0432\u044b\u0434\u0430\u043d\u043e", None))
        self.label_27.setText(QCoreApplication.translate("Form", u"\u041f\u0440\u043e\u043f\u0438\u0441\u043a\u0430", None))
        self.label_28.setText(QCoreApplication.translate("Form", u"\u0418\u043d\u0434\u0435\u043a\u0441", None))
        self.label_29.setText(QCoreApplication.translate("Form", u"\u041d\u0430\u0441\u0435\u043b\u0435\u043d\u043d\u044b\u0439 \u043f\u0443\u043d\u043a\u0442", None))
        self.label_30.setText(QCoreApplication.translate("Form", u"\u0423\u043b\u0438\u0446\u0430", None))
        self.label_31.setText(QCoreApplication.translate("Form", u"\u0414\u043e\u043c", None))
        self.label_32.setText(QCoreApplication.translate("Form", u"\u041a\u043e\u0440\u043f\u0443\u0441", None))
        self.label_33.setText(QCoreApplication.translate("Form", u"\u041a\u0432\u0430\u0440\u0442\u0438\u0440\u0430", None))
        self.label_34.setText(QCoreApplication.translate("Form", u"\u0424\u0430\u043a\u0442\u0438\u0447\u0435\u0441\u043a\u043e\u0435 \u043c\u0435\u0441\u0442\u043e \u0436\u0438\u0442\u0435\u043b\u044c\u0441\u0442\u0432\u0430", None))
        self.label_35.setText(QCoreApplication.translate("Form", u"\u0418\u043d\u0434\u0435\u043a\u0441", None))
        self.label_36.setText(QCoreApplication.translate("Form", u"\u041d\u0430\u0441\u0435\u043b\u0435\u043d\u043d\u044b\u0439 \u043f\u0443\u043d\u043a\u0442", None))
        self.label_41.setText(QCoreApplication.translate("Form", u"\u0423\u043b\u0438\u0446\u0430", None))
        self.label_42.setText(QCoreApplication.translate("Form", u"\u0414\u043e\u043c", None))
        self.label_43.setText(QCoreApplication.translate("Form", u"\u041a\u043e\u0440\u043f\u0443\u0441", None))
        self.label_44.setText(QCoreApplication.translate("Form", u"\u041a\u0432\u0430\u0440\u0442\u0438\u0440\u0430", None))
        self.label_45.setText(QCoreApplication.translate("Form", u"\u0414\u0430\u0442\u0430 \u0440\u0435\u0433\u0438\u0441\u0442\u0440\u0430\u0446\u0438\u0438 \u043f\u043e \u043c\u0435\u0441\u0442\u0443 \u0436\u0438\u0442\u0435\u043b\u044c\u0441\u0442\u0432\u0430", None))
        self.tabs.setTabText(self.tabs.indexOf(self.passport), QCoreApplication.translate("Form", u"\u041f\u0430\u0441\u043f\u043e\u0440\u0442", None))
        self.label_46.setText(QCoreApplication.translate("Form", u"\u041e\u0431\u0440\u0430\u0437\u043e\u0432\u0430\u043d\u0438\u0435", None))
        self.pushButton_3.setText(QCoreApplication.translate("Form", u"\u0414\u043e\u0431\u0430\u0432\u0438\u0442\u044c", None))
        self.pushButton.setText(QCoreApplication.translate("Form", u"\u0423\u0434\u0430\u043b\u0438\u0442\u044c", None))
        self.label_47.setText(QCoreApplication.translate("Form", u"\u0418\u043d\u043e\u0441\u0442\u0440\u0430\u043d\u043d\u044b\u0435 \u044f\u0437\u044b\u043a\u0438", None))
        self.tabs.setTabText(self.tabs.indexOf(self.education), QCoreApplication.translate("Form", u"\u041e\u0431\u0440\u0430\u0437\u043e\u0432\u043d\u0438\u0435", None))
        self.label_48.setText(QCoreApplication.translate("Form", u"\u0412\u043e\u0438\u043d\u0441\u043a\u0438\u0439 \u0443\u0447\u0435\u0442", None))
        self.label_51.setText(QCoreApplication.translate("Form", u"\u0421\u043e\u0441\u0442\u0430\u0432 (\u043f\u0440\u043e\u0444\u0438\u043b\u044c)", None))
        self.label_53.setText(QCoreApplication.translate("Form", u"\u041a\u0430\u0442\u0435\u0433\u043e\u0440\u0438\u044f \u0433\u043e\u0434\u043d\u043e\u0441\u0442\u0438 \u043a \u0432\u043e\u0435\u043d\u043d\u043e\u0439 \u0441\u043b\u0443\u0436\u0431\u0435", None))
        self.label_49.setText(QCoreApplication.translate("Form", u"\u041a\u0430\u0442\u0435\u0433\u043e\u0440\u0438\u044f \u0437\u0430\u043f\u0430\u0441\u0430", None))
        self.label_50.setText(QCoreApplication.translate("Form", u"\u0412\u043e\u0438\u043d\u0441\u043a\u043e\u0435 \u0437\u0432\u0430\u043d\u0438\u0435", None))
        self.label_52.setText(QCoreApplication.translate("Form", u"\u041f\u043e\u043b\u043d\u043e\u0435 \u043e\u0431\u043e\u0437\u043d\u0430\u0447\u0435\u043d\u0438\u0435 \u0412\u0423\u0421", None))
        self.label_55.setText(QCoreApplication.translate("Form", u"\u041d\u0430\u0438\u043c\u0435\u043d\u043e\u0432\u0430\u043d\u0438\u0435 \u0432\u043e\u0435\u043d\u043a\u043e\u043c\u0430\u0442\u0430 \u043f\u043e \u043c\u0435\u0441\u0442\u0443 \u0436\u0438\u0442\u0435\u043b\u044c\u0441\u0442\u0432\u0430", None))
        self.label_54.setText(QCoreApplication.translate("Form", u"\u0421\u043e\u0441\u0442\u043e\u0438\u0442 \u043d\u0430 \u0432\u043e\u0438\u043d\u0441\u043a\u043e\u043c \u0443\u0447\u0435\u0442\u0435", None))
        self.label_57.setText(QCoreApplication.translate("Form", u"\u0431) \u0421\u043f\u0435\u0446\u0438\u0430\u043b\u044c\u043d\u043e\u043c", None))
        self.label_56.setText(QCoreApplication.translate("Form", u"\u0430) \u041e\u0431\u0449\u0435\u043c (\u043d\u043e\u043c\u0435\u0440 \u043a\u043e\u043c\u0430\u043d\u0434\u044b, \u043f\u0430\u0440\u0442\u0438\u0438)", None))
        self.label_58.setText(QCoreApplication.translate("Form", u"\u041e\u0442\u043c\u0435\u0442\u043a\u0430 \u043e \u0441\u043d\u0430\u044f\u0442\u0438\u0438 \u0441 \u0432\u043e\u0438\u043d\u0441\u043a\u043e\u0433\u043e \u0443\u0447\u0435\u0442\u0430", None))
        self.tabs.setTabText(self.tabs.indexOf(self.military), QCoreApplication.translate("Form", u"\u0412\u043e\u0438\u043d\u0441\u043a\u0438\u0439 \u0443\u0447\u0435\u0442", None))
        self.label_5.setText(QCoreApplication.translate("Form", u"\u0421\u0442\u0430\u0442\u0443\u0441 \u0440\u0430\u0431\u043e\u0442\u043d\u0438\u043a\u0430", None))
        self.editStatuses.setText(QCoreApplication.translate("Form", u"...", None))
        self.okBtn.setText(QCoreApplication.translate("Form", u"\u041e\u043a", None))
        self.discardBtn.setText(QCoreApplication.translate("Form", u"\u041e\u0442\u043c\u0435\u043d\u0430", None))
    # retranslateUi


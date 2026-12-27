# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'new_or_change_order.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QDateEdit, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QRadioButton,
    QSizePolicy, QSpacerItem, QTabWidget, QTextEdit,
    QVBoxLayout, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(801, 746)
        self.verticalLayout_3 = QVBoxLayout(Form)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.label = QLabel(Form)
        self.label.setObjectName(u"label")

        self.horizontalLayout.addWidget(self.label)

        self.lineEdit = QLineEdit(Form)
        self.lineEdit.setObjectName(u"lineEdit")
        self.lineEdit.setMaximumSize(QSize(50, 16777215))

        self.horizontalLayout.addWidget(self.lineEdit)

        self.label_2 = QLabel(Form)
        self.label_2.setObjectName(u"label_2")

        self.horizontalLayout.addWidget(self.label_2)

        self.dateEdit = QDateEdit(Form)
        self.dateEdit.setObjectName(u"dateEdit")

        self.horizontalLayout.addWidget(self.dateEdit)

        self.horizontalSpacer_3 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer_3)

        self.verticalLayout_2 = QVBoxLayout()
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.label_3 = QLabel(Form)
        self.label_3.setObjectName(u"label_3")

        self.horizontalLayout_2.addWidget(self.label_3)

        self.comboBox = QComboBox(Form)
        self.comboBox.setObjectName(u"comboBox")

        self.horizontalLayout_2.addWidget(self.comboBox)


        self.verticalLayout_2.addLayout(self.horizontalLayout_2)

        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.label_4 = QLabel(Form)
        self.label_4.setObjectName(u"label_4")

        self.horizontalLayout_3.addWidget(self.label_4)

        self.comboBox_2 = QComboBox(Form)
        self.comboBox_2.setObjectName(u"comboBox_2")

        self.horizontalLayout_3.addWidget(self.comboBox_2)


        self.verticalLayout_2.addLayout(self.horizontalLayout_3)


        self.horizontalLayout.addLayout(self.verticalLayout_2)


        self.verticalLayout_3.addLayout(self.horizontalLayout)

        self.tabWidget = QTabWidget(Form)
        self.tabWidget.setObjectName(u"tabWidget")
        self.tab = QWidget()
        self.tab.setObjectName(u"tab")
        self.verticalLayout_4 = QVBoxLayout(self.tab)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.horizontalLayout_5 = QHBoxLayout()
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.label_7 = QLabel(self.tab)
        self.label_7.setObjectName(u"label_7")

        self.horizontalLayout_5.addWidget(self.label_7)

        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_5.addItem(self.horizontalSpacer)


        self.verticalLayout_4.addLayout(self.horizontalLayout_5)

        self.horizontalLayout_4 = QHBoxLayout()
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.label_5 = QLabel(self.tab)
        self.label_5.setObjectName(u"label_5")

        self.horizontalLayout_4.addWidget(self.label_5)

        self.dateEdit_2 = QDateEdit(self.tab)
        self.dateEdit_2.setObjectName(u"dateEdit_2")

        self.horizontalLayout_4.addWidget(self.dateEdit_2)

        self.label_6 = QLabel(self.tab)
        self.label_6.setObjectName(u"label_6")

        self.horizontalLayout_4.addWidget(self.label_6)

        self.dateEdit_3 = QDateEdit(self.tab)
        self.dateEdit_3.setObjectName(u"dateEdit_3")

        self.horizontalLayout_4.addWidget(self.dateEdit_3)


        self.verticalLayout_4.addLayout(self.horizontalLayout_4)

        self.horizontalLayout_6 = QHBoxLayout()
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.label_8 = QLabel(self.tab)
        self.label_8.setObjectName(u"label_8")

        self.horizontalLayout_6.addWidget(self.label_8)

        self.comboBox_3 = QComboBox(self.tab)
        self.comboBox_3.setObjectName(u"comboBox_3")

        self.horizontalLayout_6.addWidget(self.comboBox_3)


        self.verticalLayout_4.addLayout(self.horizontalLayout_6)

        self.horizontalLayout_7 = QHBoxLayout()
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.label_9 = QLabel(self.tab)
        self.label_9.setObjectName(u"label_9")

        self.horizontalLayout_7.addWidget(self.label_9)

        self.comboBox_4 = QComboBox(self.tab)
        self.comboBox_4.setObjectName(u"comboBox_4")

        self.horizontalLayout_7.addWidget(self.comboBox_4)


        self.verticalLayout_4.addLayout(self.horizontalLayout_7)

        self.horizontalLayout_8 = QHBoxLayout()
        self.horizontalLayout_8.setObjectName(u"horizontalLayout_8")
        self.label_10 = QLabel(self.tab)
        self.label_10.setObjectName(u"label_10")

        self.horizontalLayout_8.addWidget(self.label_10)

        self.lineEdit_2 = QLineEdit(self.tab)
        self.lineEdit_2.setObjectName(u"lineEdit_2")

        self.horizontalLayout_8.addWidget(self.lineEdit_2)

        self.horizontalSpacer_2 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_8.addItem(self.horizontalSpacer_2)

        self.label_11 = QLabel(self.tab)
        self.label_11.setObjectName(u"label_11")

        self.horizontalLayout_8.addWidget(self.label_11)

        self.lineEdit_3 = QLineEdit(self.tab)
        self.lineEdit_3.setObjectName(u"lineEdit_3")

        self.horizontalLayout_8.addWidget(self.lineEdit_3)


        self.verticalLayout_4.addLayout(self.horizontalLayout_8)

        self.horizontalLayout_9 = QHBoxLayout()
        self.horizontalLayout_9.setObjectName(u"horizontalLayout_9")
        self.label_12 = QLabel(self.tab)
        self.label_12.setObjectName(u"label_12")

        self.horizontalLayout_9.addWidget(self.label_12)

        self.textEdit = QTextEdit(self.tab)
        self.textEdit.setObjectName(u"textEdit")

        self.horizontalLayout_9.addWidget(self.textEdit)


        self.verticalLayout_4.addLayout(self.horizontalLayout_9)

        self.horizontalLayout_10 = QHBoxLayout()
        self.horizontalLayout_10.setObjectName(u"horizontalLayout_10")
        self.label_13 = QLabel(self.tab)
        self.label_13.setObjectName(u"label_13")

        self.horizontalLayout_10.addWidget(self.label_13)

        self.lineEdit_4 = QLineEdit(self.tab)
        self.lineEdit_4.setObjectName(u"lineEdit_4")

        self.horizontalLayout_10.addWidget(self.lineEdit_4)

        self.label_14 = QLabel(self.tab)
        self.label_14.setObjectName(u"label_14")

        self.horizontalLayout_10.addWidget(self.label_14)

        self.dateEdit_4 = QDateEdit(self.tab)
        self.dateEdit_4.setObjectName(u"dateEdit_4")

        self.horizontalLayout_10.addWidget(self.dateEdit_4)


        self.verticalLayout_4.addLayout(self.horizontalLayout_10)

        self.tabWidget.addTab(self.tab, "")
        self.tab_2 = QWidget()
        self.tab_2.setObjectName(u"tab_2")
        self.verticalLayout_5 = QVBoxLayout(self.tab_2)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.label_15 = QLabel(self.tab_2)
        self.label_15.setObjectName(u"label_15")

        self.verticalLayout_5.addWidget(self.label_15)

        self.horizontalLayout_12 = QHBoxLayout()
        self.horizontalLayout_12.setObjectName(u"horizontalLayout_12")
        self.label_16 = QLabel(self.tab_2)
        self.label_16.setObjectName(u"label_16")

        self.horizontalLayout_12.addWidget(self.label_16)

        self.dateEdit_5 = QDateEdit(self.tab_2)
        self.dateEdit_5.setObjectName(u"dateEdit_5")

        self.horizontalLayout_12.addWidget(self.dateEdit_5)

        self.label_17 = QLabel(self.tab_2)
        self.label_17.setObjectName(u"label_17")

        self.horizontalLayout_12.addWidget(self.label_17)

        self.lineEdit_5 = QLineEdit(self.tab_2)
        self.lineEdit_5.setObjectName(u"lineEdit_5")

        self.horizontalLayout_12.addWidget(self.lineEdit_5)


        self.verticalLayout_5.addLayout(self.horizontalLayout_12)

        self.horizontalLayout_13 = QHBoxLayout()
        self.horizontalLayout_13.setObjectName(u"horizontalLayout_13")
        self.label_18 = QLabel(self.tab_2)
        self.label_18.setObjectName(u"label_18")

        self.horizontalLayout_13.addWidget(self.label_18)

        self.dateEdit_6 = QDateEdit(self.tab_2)
        self.dateEdit_6.setObjectName(u"dateEdit_6")

        self.horizontalLayout_13.addWidget(self.dateEdit_6)


        self.verticalLayout_5.addLayout(self.horizontalLayout_13)

        self.horizontalLayout_14 = QHBoxLayout()
        self.horizontalLayout_14.setObjectName(u"horizontalLayout_14")
        self.label_19 = QLabel(self.tab_2)
        self.label_19.setObjectName(u"label_19")

        self.horizontalLayout_14.addWidget(self.label_19)

        self.lineEdit_6 = QLineEdit(self.tab_2)
        self.lineEdit_6.setObjectName(u"lineEdit_6")

        self.horizontalLayout_14.addWidget(self.lineEdit_6)


        self.verticalLayout_5.addLayout(self.horizontalLayout_14)

        self.horizontalLayout_15 = QHBoxLayout()
        self.horizontalLayout_15.setObjectName(u"horizontalLayout_15")
        self.label_20 = QLabel(self.tab_2)
        self.label_20.setObjectName(u"label_20")

        self.horizontalLayout_15.addWidget(self.label_20)

        self.textEdit_2 = QTextEdit(self.tab_2)
        self.textEdit_2.setObjectName(u"textEdit_2")

        self.horizontalLayout_15.addWidget(self.textEdit_2)


        self.verticalLayout_5.addLayout(self.horizontalLayout_15)

        self.tabWidget.addTab(self.tab_2, "")
        self.tab_3 = QWidget()
        self.tab_3.setObjectName(u"tab_3")
        self.verticalLayout_7 = QVBoxLayout(self.tab_3)
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.label_21 = QLabel(self.tab_3)
        self.label_21.setObjectName(u"label_21")

        self.verticalLayout_7.addWidget(self.label_21)

        self.horizontalLayout_16 = QHBoxLayout()
        self.horizontalLayout_16.setObjectName(u"horizontalLayout_16")
        self.label_22 = QLabel(self.tab_3)
        self.label_22.setObjectName(u"label_22")

        self.horizontalLayout_16.addWidget(self.label_22)

        self.dateEdit_7 = QDateEdit(self.tab_3)
        self.dateEdit_7.setObjectName(u"dateEdit_7")

        self.horizontalLayout_16.addWidget(self.dateEdit_7)

        self.label_26 = QLabel(self.tab_3)
        self.label_26.setObjectName(u"label_26")

        self.horizontalLayout_16.addWidget(self.label_26)

        self.dateEdit_8 = QDateEdit(self.tab_3)
        self.dateEdit_8.setObjectName(u"dateEdit_8")

        self.horizontalLayout_16.addWidget(self.dateEdit_8)


        self.verticalLayout_7.addLayout(self.horizontalLayout_16)

        self.horizontalLayout_17 = QHBoxLayout()
        self.horizontalLayout_17.setObjectName(u"horizontalLayout_17")
        self.label_23 = QLabel(self.tab_3)
        self.label_23.setObjectName(u"label_23")
        self.label_23.setMaximumSize(QSize(50, 16777215))

        self.horizontalLayout_17.addWidget(self.label_23)

        self.lineEdit_7 = QLineEdit(self.tab_3)
        self.lineEdit_7.setObjectName(u"lineEdit_7")
        self.lineEdit_7.setMaximumSize(QSize(50, 16777215))

        self.horizontalLayout_17.addWidget(self.lineEdit_7)

        self.label_27 = QLabel(self.tab_3)
        self.label_27.setObjectName(u"label_27")

        self.horizontalLayout_17.addWidget(self.label_27)


        self.verticalLayout_7.addLayout(self.horizontalLayout_17)

        self.horizontalLayout_18 = QHBoxLayout()
        self.horizontalLayout_18.setObjectName(u"horizontalLayout_18")
        self.label_24 = QLabel(self.tab_3)
        self.label_24.setObjectName(u"label_24")

        self.horizontalLayout_18.addWidget(self.label_24)

        self.dateEdit_9 = QDateEdit(self.tab_3)
        self.dateEdit_9.setObjectName(u"dateEdit_9")

        self.horizontalLayout_18.addWidget(self.dateEdit_9)

        self.label_28 = QLabel(self.tab_3)
        self.label_28.setObjectName(u"label_28")

        self.horizontalLayout_18.addWidget(self.label_28)

        self.dateEdit_10 = QDateEdit(self.tab_3)
        self.dateEdit_10.setObjectName(u"dateEdit_10")

        self.horizontalLayout_18.addWidget(self.dateEdit_10)


        self.verticalLayout_7.addLayout(self.horizontalLayout_18)

        self.horizontalLayout_19 = QHBoxLayout()
        self.horizontalLayout_19.setObjectName(u"horizontalLayout_19")
        self.label_25 = QLabel(self.tab_3)
        self.label_25.setObjectName(u"label_25")

        self.horizontalLayout_19.addWidget(self.label_25)

        self.verticalLayout_6 = QVBoxLayout()
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.radioButton = QRadioButton(self.tab_3)
        self.radioButton.setObjectName(u"radioButton")

        self.verticalLayout_6.addWidget(self.radioButton)

        self.radioButton_2 = QRadioButton(self.tab_3)
        self.radioButton_2.setObjectName(u"radioButton_2")

        self.verticalLayout_6.addWidget(self.radioButton_2)

        self.horizontalLayout_20 = QHBoxLayout()
        self.horizontalLayout_20.setObjectName(u"horizontalLayout_20")
        self.radioButton_3 = QRadioButton(self.tab_3)
        self.radioButton_3.setObjectName(u"radioButton_3")

        self.horizontalLayout_20.addWidget(self.radioButton_3)

        self.lineEdit_8 = QLineEdit(self.tab_3)
        self.lineEdit_8.setObjectName(u"lineEdit_8")

        self.horizontalLayout_20.addWidget(self.lineEdit_8)


        self.verticalLayout_6.addLayout(self.horizontalLayout_20)


        self.horizontalLayout_19.addLayout(self.verticalLayout_6)


        self.verticalLayout_7.addLayout(self.horizontalLayout_19)

        self.tabWidget.addTab(self.tab_3, "")
        self.tab_4 = QWidget()
        self.tab_4.setObjectName(u"tab_4")
        self.verticalLayout_8 = QVBoxLayout(self.tab_4)
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.label_29 = QLabel(self.tab_4)
        self.label_29.setObjectName(u"label_29")

        self.verticalLayout_8.addWidget(self.label_29)

        self.horizontalLayout_21 = QHBoxLayout()
        self.horizontalLayout_21.setObjectName(u"horizontalLayout_21")
        self.label_30 = QLabel(self.tab_4)
        self.label_30.setObjectName(u"label_30")

        self.horizontalLayout_21.addWidget(self.label_30)

        self.lineEdit_9 = QLineEdit(self.tab_4)
        self.lineEdit_9.setObjectName(u"lineEdit_9")

        self.horizontalLayout_21.addWidget(self.lineEdit_9)


        self.verticalLayout_8.addLayout(self.horizontalLayout_21)

        self.horizontalLayout_22 = QHBoxLayout()
        self.horizontalLayout_22.setObjectName(u"horizontalLayout_22")
        self.label_31 = QLabel(self.tab_4)
        self.label_31.setObjectName(u"label_31")

        self.horizontalLayout_22.addWidget(self.label_31)

        self.lineEdit_10 = QLineEdit(self.tab_4)
        self.lineEdit_10.setObjectName(u"lineEdit_10")
        self.lineEdit_10.setMaximumSize(QSize(50, 16777215))

        self.horizontalLayout_22.addWidget(self.lineEdit_10)

        self.label_36 = QLabel(self.tab_4)
        self.label_36.setObjectName(u"label_36")

        self.horizontalLayout_22.addWidget(self.label_36)


        self.verticalLayout_8.addLayout(self.horizontalLayout_22)

        self.horizontalLayout_23 = QHBoxLayout()
        self.horizontalLayout_23.setObjectName(u"horizontalLayout_23")
        self.label_32 = QLabel(self.tab_4)
        self.label_32.setObjectName(u"label_32")

        self.horizontalLayout_23.addWidget(self.label_32)

        self.dateEdit_11 = QDateEdit(self.tab_4)
        self.dateEdit_11.setObjectName(u"dateEdit_11")

        self.horizontalLayout_23.addWidget(self.dateEdit_11)

        self.label_37 = QLabel(self.tab_4)
        self.label_37.setObjectName(u"label_37")

        self.horizontalLayout_23.addWidget(self.label_37)

        self.dateEdit_12 = QDateEdit(self.tab_4)
        self.dateEdit_12.setObjectName(u"dateEdit_12")

        self.horizontalLayout_23.addWidget(self.dateEdit_12)


        self.verticalLayout_8.addLayout(self.horizontalLayout_23)

        self.horizontalLayout_24 = QHBoxLayout()
        self.horizontalLayout_24.setObjectName(u"horizontalLayout_24")
        self.label_33 = QLabel(self.tab_4)
        self.label_33.setObjectName(u"label_33")

        self.horizontalLayout_24.addWidget(self.label_33)

        self.lineEdit_11 = QLineEdit(self.tab_4)
        self.lineEdit_11.setObjectName(u"lineEdit_11")

        self.horizontalLayout_24.addWidget(self.lineEdit_11)


        self.verticalLayout_8.addLayout(self.horizontalLayout_24)

        self.horizontalLayout_25 = QHBoxLayout()
        self.horizontalLayout_25.setObjectName(u"horizontalLayout_25")
        self.label_34 = QLabel(self.tab_4)
        self.label_34.setObjectName(u"label_34")

        self.horizontalLayout_25.addWidget(self.label_34)

        self.lineEdit_12 = QLineEdit(self.tab_4)
        self.lineEdit_12.setObjectName(u"lineEdit_12")

        self.horizontalLayout_25.addWidget(self.lineEdit_12)


        self.verticalLayout_8.addLayout(self.horizontalLayout_25)

        self.horizontalLayout_26 = QHBoxLayout()
        self.horizontalLayout_26.setObjectName(u"horizontalLayout_26")
        self.label_35 = QLabel(self.tab_4)
        self.label_35.setObjectName(u"label_35")

        self.horizontalLayout_26.addWidget(self.label_35)

        self.lineEdit_13 = QLineEdit(self.tab_4)
        self.lineEdit_13.setObjectName(u"lineEdit_13")

        self.horizontalLayout_26.addWidget(self.lineEdit_13)


        self.verticalLayout_8.addLayout(self.horizontalLayout_26)

        self.tabWidget.addTab(self.tab_4, "")

        self.verticalLayout_3.addWidget(self.tabWidget)

        self.horizontalLayout_11 = QHBoxLayout()
        self.horizontalLayout_11.setObjectName(u"horizontalLayout_11")
        self.horizontalSpacer_4 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_11.addItem(self.horizontalSpacer_4)

        self.pushButton = QPushButton(Form)
        self.pushButton.setObjectName(u"pushButton")

        self.horizontalLayout_11.addWidget(self.pushButton)

        self.pushButton_2 = QPushButton(Form)
        self.pushButton_2.setObjectName(u"pushButton_2")

        self.horizontalLayout_11.addWidget(self.pushButton_2)

        self.pushButton_3 = QPushButton(Form)
        self.pushButton_3.setObjectName(u"pushButton_3")

        self.horizontalLayout_11.addWidget(self.pushButton_3)


        self.verticalLayout_3.addLayout(self.horizontalLayout_11)


        self.retranslateUi(Form)

        self.tabWidget.setCurrentIndex(3)


        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.label.setText(QCoreApplication.translate("Form", u"\u041f\u0440\u0438\u043a\u0430\u0437 \u2116", None))
        self.label_2.setText(QCoreApplication.translate("Form", u"\u043e\u0442", None))
        self.label_3.setText(QCoreApplication.translate("Form", u"\u0420\u0430\u0431\u043e\u0442\u043d\u0438\u043a", None))
        self.label_4.setText(QCoreApplication.translate("Form", u"\u0422\u0438\u043f", None))
        self.label_7.setText(QCoreApplication.translate("Form", u"\u041f\u0440\u0438\u043d\u044f\u0442\u044c \u043d\u0430 \u0440\u0430\u0431\u043e\u0442\u0443", None))
        self.label_5.setText(QCoreApplication.translate("Form", u"\u0441", None))
        self.label_6.setText(QCoreApplication.translate("Form", u"\u043f\u043e", None))
        self.label_8.setText(QCoreApplication.translate("Form", u"\u041f\u043e\u0434\u0440\u0430\u0437\u0434\u0435\u043b\u0435\u043d\u0438\u0435", None))
        self.label_9.setText(QCoreApplication.translate("Form", u"\u0414\u043e\u043b\u0436\u043d\u043e\u0441\u0442\u044c", None))
        self.label_10.setText(QCoreApplication.translate("Form", u"\u041e\u043a\u043b\u0430\u0434", None))
        self.label_11.setText(QCoreApplication.translate("Form", u"\u041d\u0430\u0434\u0431\u0430\u0432\u043a\u0430", None))
        self.label_12.setText(QCoreApplication.translate("Form", u"\u041f\u0440\u0438\u043c\u0435\u0447\u0430\u043d\u0438\u0435", None))
        self.label_13.setText(QCoreApplication.translate("Form", u"\u0422\u0440\u0443\u0434\u043e\u0432\u043e\u0439 \u0434\u043e\u0433\u043e\u0432\u043e\u0440 \u2116", None))
        self.label_14.setText(QCoreApplication.translate("Form", u"\u043e\u0442", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab), QCoreApplication.translate("Form", u"\u041f\u0440\u0438\u0435\u043c", None))
        self.label_15.setText(QCoreApplication.translate("Form", u"\u0423\u0432\u043e\u043b\u0438\u0442\u044c \u0441 \u0440\u0430\u0431\u043e\u0442\u044b", None))
        self.label_16.setText(QCoreApplication.translate("Form", u"\u041f\u0440\u0435\u043a\u0440\u0430\u0442\u0438\u0442\u044c \u0434\u0435\u0439\u0441\u0442\u0432\u0438\u0435 \u0442\u0440\u0443\u0434\u043e\u0432\u043e\u0433\u043e \u0434\u043e\u0433\u043e\u0432\u0440\u0430 \u043e\u0442", None))
        self.label_17.setText(QCoreApplication.translate("Form", u"\u2116", None))
        self.label_18.setText(QCoreApplication.translate("Form", u"\u0423\u0432\u043e\u043b\u0438\u0442\u044c", None))
        self.label_19.setText(QCoreApplication.translate("Form", u"\u041e\u0441\u043d\u043e\u0432\u0430\u043d\u0438\u0435", None))
        self.label_20.setText(QCoreApplication.translate("Form", u"\u041f\u0440\u0438\u043c\u0435\u0447\u0430\u043d\u0438\u0435", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_2), QCoreApplication.translate("Form", u"\u0423\u0432\u043e\u043b\u044c\u043d\u0435\u043d\u0438\u0435", None))
        self.label_21.setText(QCoreApplication.translate("Form", u"\u041f\u0440\u0435\u0434\u043e\u0441\u0442\u0430\u0432\u0438\u0442\u044c \u043e\u0442\u043f\u0443\u0441\u043a", None))
        self.label_22.setText(QCoreApplication.translate("Form", u"\u0417\u0430 \u043f\u0435\u0440\u0438\u043e\u0434 \u0440\u0430\u0431\u043e\u0442\u044b \u0441", None))
        self.label_26.setText(QCoreApplication.translate("Form", u"\u043f\u043e", None))
        self.label_23.setText(QCoreApplication.translate("Form", u"\u043d\u0430", None))
        self.label_27.setText(QCoreApplication.translate("Form", u"\u043a\u0430\u043b\u0435\u043d\u0434\u0430\u0440\u043d\u044b\u0445 \u0434\u043d\u0435\u0439", None))
        self.label_24.setText(QCoreApplication.translate("Form", u"\u0441", None))
        self.label_28.setText(QCoreApplication.translate("Form", u"\u043f\u043e", None))
        self.label_25.setText(QCoreApplication.translate("Form", u"\u0412\u0438\u0434 \u043e\u0442\u043f\u0443\u0441\u043a\u0430", None))
        self.radioButton.setText(QCoreApplication.translate("Form", u"\u0415\u0436\u0435\u0433\u043e\u0434\u043d\u044b\u0439", None))
        self.radioButton_2.setText(QCoreApplication.translate("Form", u"\u0415\u0434\u0438\u043d\u043e\u0440\u0430\u0437\u043e\u0432\u044b\u0439", None))
        self.radioButton_3.setText(QCoreApplication.translate("Form", u"\u0414\u0440\u0443\u0433\u043e\u0435", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_3), QCoreApplication.translate("Form", u"\u041e\u0442\u043f\u0443\u0441\u043a", None))
        self.label_29.setText(QCoreApplication.translate("Form", u"\u041d\u0430\u043f\u0440\u0430\u0432\u0438\u0442\u044c \u0432 \u043a\u043e\u043c\u0430\u043d\u0434\u0438\u0440\u043e\u0432\u043a\u0443", None))
        self.label_30.setText(QCoreApplication.translate("Form", u"\u041c\u0435\u0441\u0442\u043e", None))
        self.label_31.setText(QCoreApplication.translate("Form", u"\u0421\u0440\u043e\u043a\u043e\u043c \u043d\u0430", None))
        self.label_36.setText(QCoreApplication.translate("Form", u"\u043a\u0430\u043b\u0435\u043d\u0434\u0430\u0440\u043d\u044b\u0445 \u0434\u043d\u0435\u0439", None))
        self.label_32.setText(QCoreApplication.translate("Form", u"\u0441", None))
        self.label_37.setText(QCoreApplication.translate("Form", u"\u043f\u043e", None))
        self.label_33.setText(QCoreApplication.translate("Form", u"\u0446\u0435\u043b\u044c", None))
        self.label_34.setText(QCoreApplication.translate("Form", u"\u0437\u0430 \u0441\u0447\u0435\u0442 \u0441\u0440\u0435\u0434\u0441\u0442\u0432", None))
        self.label_35.setText(QCoreApplication.translate("Form", u"\u041e\u0441\u043d\u043e\u0432\u0430\u043d\u0438\u0435 (\u0434\u043e\u043a\u0443\u043c\u0435\u043d\u0442, \u043d\u043e\u043c\u0435\u0440, \u0434\u0430\u0442\u0430)", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_4), QCoreApplication.translate("Form", u"\u041a\u043e\u043c\u0430\u043d\u0434\u0438\u0440\u043e\u0432\u043a\u0430", None))
        self.pushButton.setText(QCoreApplication.translate("Form", u"\u041f\u0435\u0447\u0430\u0442\u044c", None))
        self.pushButton_2.setText(QCoreApplication.translate("Form", u"\u041e\u0444\u043e\u0440\u043c\u0438\u0442\u044c", None))
        self.pushButton_3.setText(QCoreApplication.translate("Form", u"\u041e\u0442\u043c\u0435\u043d\u0430", None))
    # retranslateUi


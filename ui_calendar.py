# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'calendar.ui'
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
from PySide6.QtWidgets import (QAbstractItemView, QApplication, QCheckBox, QDateEdit,
    QHBoxLayout, QHeaderView, QLabel, QPushButton,
    QSizePolicy, QSpacerItem, QTableView, QToolButton,
    QTreeView, QVBoxLayout, QWidget)

class Ui_CalendarWindow(object):
    def setupUi(self, CalendarWindow):
        if not CalendarWindow.objectName():
            CalendarWindow.setObjectName(u"CalendarWindow")
        CalendarWindow.resize(790, 535)
        self.verticalLayout = QVBoxLayout(CalendarWindow)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.label = QLabel(CalendarWindow)
        self.label.setObjectName(u"label")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Minimum)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.label.sizePolicy().hasHeightForWidth())
        self.label.setSizePolicy(sizePolicy)

        self.horizontalLayout.addWidget(self.label)

        self.startDate = QDateEdit(CalendarWindow)
        self.startDate.setObjectName(u"startDate")
        self.startDate.setKeyboardTracking(False)
        self.startDate.setCalendarPopup(True)

        self.horizontalLayout.addWidget(self.startDate)

        self.today = QPushButton(CalendarWindow)
        self.today.setObjectName(u"today")

        self.horizontalLayout.addWidget(self.today)

        self.verticalLayout_2 = QVBoxLayout()
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.label_2 = QLabel(CalendarWindow)
        self.label_2.setObjectName(u"label_2")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Preferred)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.label_2.sizePolicy().hasHeightForWidth())
        self.label_2.setSizePolicy(sizePolicy1)

        self.verticalLayout_2.addWidget(self.label_2)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setSpacing(2)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.previousDay = QToolButton(CalendarWindow)
        self.previousDay.setObjectName(u"previousDay")
        self.previousDay.setArrowType(Qt.ArrowType.LeftArrow)

        self.horizontalLayout_2.addWidget(self.previousDay)

        self.nextDay = QToolButton(CalendarWindow)
        self.nextDay.setObjectName(u"nextDay")
        self.nextDay.setArrowType(Qt.ArrowType.RightArrow)

        self.horizontalLayout_2.addWidget(self.nextDay)


        self.verticalLayout_2.addLayout(self.horizontalLayout_2)


        self.horizontalLayout.addLayout(self.verticalLayout_2)

        self.verticalLayout_3 = QVBoxLayout()
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.label_3 = QLabel(CalendarWindow)
        self.label_3.setObjectName(u"label_3")

        self.verticalLayout_3.addWidget(self.label_3)

        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setSpacing(2)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.previousMonth = QToolButton(CalendarWindow)
        self.previousMonth.setObjectName(u"previousMonth")
        self.previousMonth.setArrowType(Qt.ArrowType.LeftArrow)

        self.horizontalLayout_3.addWidget(self.previousMonth)

        self.nextMonth = QToolButton(CalendarWindow)
        self.nextMonth.setObjectName(u"nextMonth")
        self.nextMonth.setArrowType(Qt.ArrowType.RightArrow)

        self.horizontalLayout_3.addWidget(self.nextMonth)


        self.verticalLayout_3.addLayout(self.horizontalLayout_3)


        self.horizontalLayout.addLayout(self.verticalLayout_3)

        self.navigationSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.navigationSpacer)


        self.verticalLayout.addLayout(self.horizontalLayout)

        self.horizontalLayout_4 = QHBoxLayout()
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.treeView = QTreeView(CalendarWindow)
        self.treeView.setObjectName(u"treeView")
        self.treeView.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.treeView.setHeaderHidden(True)
        self.treeView.setMaximumSize(QSize(150, 16777215))

        self.horizontalLayout_4.addWidget(self.treeView)

        self.tableView = QTableView(CalendarWindow)
        self.tableView.setObjectName(u"tableView")
        self.tableView.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.tableView.setHorizontalScrollMode(QAbstractItemView.ScrollMode.ScrollPerPixel)
        self.tableView.setAlternatingRowColors(True)

        self.horizontalLayout_4.addWidget(self.tableView)


        self.verticalLayout.addLayout(self.horizontalLayout_4)

        self.horizontalLayout_6 = QHBoxLayout()
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.showHours = QCheckBox(CalendarWindow)
        self.showHours.setObjectName(u"showHours")
        self.showHours.setChecked(True)

        self.horizontalLayout_6.addWidget(self.showHours)

        self.showBirthdays = QCheckBox(CalendarWindow)
        self.showBirthdays.setObjectName(u"showBirthdays")
        self.showBirthdays.setChecked(True)

        self.horizontalLayout_6.addWidget(self.showBirthdays)

        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_6.addItem(self.horizontalSpacer)

        self.close = QPushButton(CalendarWindow)
        self.close.setObjectName(u"close")

        self.horizontalLayout_6.addWidget(self.close)


        self.verticalLayout.addLayout(self.horizontalLayout_6)


        self.retranslateUi(CalendarWindow)

        QMetaObject.connectSlotsByName(CalendarWindow)
    # setupUi

    def retranslateUi(self, CalendarWindow):
        CalendarWindow.setWindowTitle(QCoreApplication.translate("CalendarWindow", u"\u041a\u0430\u043b\u0435\u043d\u0434\u0430\u0440\u044c \u043a\u0430\u0434\u0440\u043e\u0432\u0438\u043a\u0430", None))
        self.label.setText(QCoreApplication.translate("CalendarWindow", u"\u0418\u043d\u0442\u0435\u0440\u0432\u0430\u043b \u0441", None))
        self.startDate.setDisplayFormat(QCoreApplication.translate("CalendarWindow", u"dd.MM.yyyy", None))
        self.today.setText(QCoreApplication.translate("CalendarWindow", u"\u0421\u0435\u0433\u043e\u0434\u043d\u044f", None))
        self.label_2.setText(QCoreApplication.translate("CalendarWindow", u"\u0414\u0435\u043d\u044c", None))
#if QT_CONFIG(tooltip)
        self.previousDay.setToolTip(QCoreApplication.translate("CalendarWindow", u"\u041f\u0440\u0435\u0434\u044b\u0434\u0443\u0449\u0438\u0439 \u0434\u0435\u043d\u044c", None))
#endif // QT_CONFIG(tooltip)
#if QT_CONFIG(tooltip)
        self.nextDay.setToolTip(QCoreApplication.translate("CalendarWindow", u"\u0421\u043b\u0435\u0434\u0443\u044e\u0449\u0438\u0439 \u0434\u0435\u043d\u044c", None))
#endif // QT_CONFIG(tooltip)
        self.label_3.setText(QCoreApplication.translate("CalendarWindow", u"\u041c\u0435\u0441\u044f\u0446", None))
#if QT_CONFIG(tooltip)
        self.previousMonth.setToolTip(QCoreApplication.translate("CalendarWindow", u"\u041f\u0440\u0435\u0434\u044b\u0434\u0443\u0449\u0438\u0439 \u043c\u0435\u0441\u044f\u0446", None))
#endif // QT_CONFIG(tooltip)
#if QT_CONFIG(tooltip)
        self.nextMonth.setToolTip(QCoreApplication.translate("CalendarWindow", u"\u0421\u043b\u0435\u0434\u0443\u044e\u0449\u0438\u0439 \u043c\u0435\u0441\u044f\u0446", None))
#endif // QT_CONFIG(tooltip)
        self.showHours.setText(QCoreApplication.translate("CalendarWindow", u"\u041e\u0442\u0440\u0430\u0431\u043e\u0442\u0430\u043d\u043d\u044b\u0435 \u0447\u0430\u0441\u044b", None))
        self.showBirthdays.setText(QCoreApplication.translate("CalendarWindow", u"\u0414\u043d\u0438 \u0440\u043e\u0436\u0434\u0435\u043d\u0438\u044f", None))
        self.close.setText(QCoreApplication.translate("CalendarWindow", u"\u041e\u041a", None))
    # retranslateUi


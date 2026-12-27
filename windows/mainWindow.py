from ui_mainwindow import Ui_MainWindow
from PySide6.QtWidgets import QMainWindow
from windows.calendar_window import open_calendar
from windows.dialogs.addgroups import open_directory_groups
from windows.orders import open_orders
from windows.settings import open_settings
from windows.sprav import open_directory
from windows.workers import open_workers


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.ui.openSettingsWindow.triggered.connect(lambda :open_settings(self))
        self.ui.openWorkersWindow.triggered.connect(lambda :open_workers(self))
        self.ui.action_2.triggered.connect(lambda :open_calendar(self))
        self.ui.action_3.triggered.connect(lambda :open_orders(self))
        self.ui.action_6.triggered.connect(lambda :open_directory_groups(self))
        self.ui.action_8.triggered.connect(lambda :open_directory(self, "employee_statuses"))
        self.ui.action_9.triggered.connect(lambda :open_directory(self, "day_statuses"))
        self.ui.action_11.triggered.connect(lambda :open_directory(self, "languages"))
        self.ui.exitAction.triggered.connect(self.close)




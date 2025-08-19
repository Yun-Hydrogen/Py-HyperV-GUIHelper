import qfluentwidgets
from PyQt5.QtGui import QIcon
from PyQt5.QtWidgets import QApplication
from qfluentwidgets import FluentIcon, MSFluentWindow, NavigationItemPosition
from  PyQt5.QtCore import Qt
import sys


class PyHVHelper(MSFluentWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Hyper-V辅助工具")
        self.setWindowIcon(QIcon("UIs/src/ICO.png"))
        self.setFixedSize(920, 540)
        self.setMicaEffectEnabled(False)


if __name__ == "__main__":
    QApplication.setHighDpiScaleFactorRoundingPolicy(Qt.HighDpiScaleFactorRoundingPolicy.PassThrough)
    # noinspection PyTypeChecker
    QApplication.setAttribute(Qt.AA_EnableHighDpiScaling)
    # noinspection PyTypeChecker
    QApplication.setAttribute(Qt.AA_UseHighDpiPixmaps)
    app = QApplication(sys.argv)
    w = PyHVHelper()
    w.show()
    app.exec_()



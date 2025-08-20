import qfluentwidgets
from PyQt5.QtGui import QIcon
from PyQt5.QtWidgets import QApplication
from qfluentwidgets import FluentIcon, MSFluentWindow, NavigationItemPosition
from  PyQt5.QtCore import Qt
import sys
from interface.select_interface import select_interfance

class PyHVHelper(MSFluentWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Hyper-V辅助工具")
        self.setWindowIcon(QIcon("res/PyHVHyper.png"))
        self.setFixedSize(920, 540)
        self.setMicaEffectEnabled(False)

        self.select_interface = select_interfance(self)
        self.addSubInterface(self.select_interface,FluentIcon.HOME_FILL,"选择虚拟机",)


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



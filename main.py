from qfluentwidgets import setThemeColor,setTheme,SplashScreen,NavigationItemPosition
from PyQt5.QtGui import QIcon
from PyQt5.QtWidgets import QApplication
from qfluentwidgets import FluentIcon, MSFluentWindow
from  PyQt5.QtCore import Qt,QSize
import sys,time

from interface.select_interface import select_interface
from interface.log_interface import log_interface
from config.config import theme_color,theme_style

class PyHVHelper(MSFluentWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Hyper-V辅助工具")
        self.setWindowFlags(Qt.MSWindowsFixedSizeDialogHint)
        self.setWindowFlags(Qt.WindowMinimizeButtonHint | Qt.WindowCloseButtonHint)
        self.setWindowIcon(QIcon("res/PyHVHyper.png"))
        self.setFixedSize(920, 540)
        self.setMicaEffectEnabled(False)
        self.splashScreen = SplashScreen(self.windowIcon(), self)
        self.splashScreen.setIconSize(QSize(102, 102))
        self.show()
        
        setTheme(theme_style)
        setThemeColor(theme_color)
        #装载页面
        self.select_interface = select_interface(self)
        self.log_interface = log_interface(self)
        self.addSubInterface(self.select_interface,FluentIcon.HOME_FILL,"选择虚拟机",)
        self.addSubInterface(self.log_interface,FluentIcon.COMMAND_PROMPT,"控制台日志",position=NavigationItemPosition.BOTTOM)
        
        time.sleep(1)
        self.splashScreen.finish()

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



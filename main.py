from qfluentwidgets import setThemeColor,setTheme,SplashScreen,NavigationItemPosition,Theme
from PyQt5.QtGui import QIcon
from PyQt5.QtWidgets import QApplication
from qfluentwidgets import FluentIcon, MSFluentWindow
from  PyQt5.QtCore import Qt,QSize
import sys,time
from interface.select_interface import select_interface
from interface.log_interface import log_interface
from module.debugprint import *
class PyHVHelper(MSFluentWindow):
    def __init__(self):
        super().__init__()
        goinfo("程序正在初始化...")
        self.setWindowTitle("Hyper-V辅助工具箱")
        self.setWindowFlags(Qt.WindowType.MSWindowsFixedSizeDialogHint)
        self.setWindowFlags(Qt.WindowType.WindowMinimizeButtonHint)
        self.setWindowFlags(Qt.WindowType.WindowCloseButtonHint)
        self.setWindowIcon(QIcon("res/PyHVHyper.png"))
        self.setFixedSize(920, 540)
        self.setMicaEffectEnabled(False)
        self.splashScreen = SplashScreen(self.windowIcon(), self)
        self.splashScreen.setIconSize(QSize(102, 102))
        self.show()
        setTheme(Theme.AUTO)
        setThemeColor("#66CCFF")
        #装载页面
        self.select_interface = select_interface(self)
        self.log_interface = log_interface(self)
        self.addSubInterface(self.select_interface,FluentIcon.HOME,"选择虚拟机",)
        self.addSubInterface(self.log_interface,FluentIcon.COMMAND_PROMPT,"控制台日志",position=NavigationItemPosition.BOTTOM)
        
        time.sleep(1)
        self.splashScreen.finish()

if __name__ == "__main__":
    QApplication.setHighDpiScaleFactorRoundingPolicy(Qt.HighDpiScaleFactorRoundingPolicy.PassThrough)
    # 修复Qt.AA_EnableHighDpiScaling属性访问错误
    if hasattr(Qt, 'AA_EnableHighDpiScaling'):
        aa_enable_high_dpi_scaling = getattr(Qt, 'AA_EnableHighDpiScaling')
        QApplication.setAttribute(aa_enable_high_dpi_scaling)
    # 修复Qt.AA_UseHighDpiPixmaps属性访问错误
    if hasattr(Qt, 'AA_UseHighDpiPixmaps'):
        aa_use_high_dpi_pixmaps = getattr(Qt, 'AA_UseHighDpiPixmaps')
        QApplication.setAttribute(aa_use_high_dpi_pixmaps)
    app = QApplication(sys.argv)
    w = PyHVHelper()
    w.show()
    app.exec_()



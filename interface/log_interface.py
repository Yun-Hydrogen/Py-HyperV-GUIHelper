from PyQt5.QtWidgets import QWidget
from interface.Ui_log_interface import Ui_log_interface
from PyQt5 import QtGui
import sys
from io import StringIO

try:
    from ansi2html import Ansi2HTMLConverter
    ANSI_SUPPORT = True
except ImportError:
    ANSI_SUPPORT = False



class LogStream(StringIO):
    def __init__(self, text_edit, original_stdout):
        super().__init__()
        self.text_edit = text_edit
        self.original_stdout = original_stdout
        if ANSI_SUPPORT:
            self.ansi_converter = Ansi2HTMLConverter(inline=True)

    def write(self, text):
        # 写入到GUI文本框
        self.text_edit.moveCursor(QtGui.QTextCursor.End)
        
        if ANSI_SUPPORT:
            # 将ANSI颜色代码转换为HTML，并使用appendHtml（适用于QTextEdit）
            html_text = self.ansi_converter.convert(text, full=False)
            self.text_edit.appendHtml(html_text)
        else:
            # 直接追加纯文本
            self.text_edit.appendPlainText(text)
            
        self.text_edit.ensureCursorVisible()
        
        # 同时写入到原始stdout（控制台）
        self.original_stdout.write(text)
        self.original_stdout.flush()


class log_interface(QWidget, Ui_log_interface):
    def __init__(self, parent=None):
        super().__init__(parent=parent)
        self.setupUi(self)
        
        # 创建日志流并重定向sys.stdout
        self.original_stdout = sys.stdout
        self.log_stream = LogStream(self.PlainTextEdit, self.original_stdout)
        sys.stdout = self.log_stream
        
    def closeEvent(self, event):
        # 恢复标准输出
        sys.stdout = self.original_stdout
        super().closeEvent(event)
from PyQt5.QtWidgets import QWidget
from interface.Ui_log_interface import Ui_log_interface
from PyQt5 import QtGui
import sys
from io import StringIO



class LogStream(StringIO):
    def __init__(self, text_edit, original_stdout):
        super().__init__()
        self.text_edit = text_edit
        self.original_stdout = original_stdout

    def write(self, text):
        # 写入到GUI文本框
        self.text_edit.moveCursor(QtGui.QTextCursor.End)
        self.text_edit.insertPlainText(text)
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
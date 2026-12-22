from PyQt6.QtWidgets import QApplication
from PyQt6.QtCore import Qt
import sys 


QApplication.setAttribute(
    Qt.ApplicationAttribute.AA_ShareOpenGLContexts
)

app = QApplication(sys.argv)

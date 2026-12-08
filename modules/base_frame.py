from PyQt6.QtWidgets import QFrame, QVBoxLayout


class BaseFrame(QFrame):
    def __init__(self, parent=None, color: str = "transparent", radius: str = "0",height: int = None, width: int = None, layout_class = QVBoxLayout):
        super().__init__(parent)
        self.setStyleSheet(f"background-color: {color}; border-radius:{radius}px")
        if width is not None and height is not None:
            self.setFixedSize(width, height)
        self.frame_layout = layout_class()
        self.setLayout(self.frame_layout)
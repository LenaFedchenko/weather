from PyQt6.QtWidgets import QDialog, QFrame, QVBoxLayout, QHBoxLayout, QPushButton
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QIcon
from PyQt6.QtSvgWidgets import QSvgWidget
from PyQt6.QtWebEngineWidgets import QWebEngineView
import os
import io
import folium


class SettingsModal(QDialog):
    def __init__(self, parent: QFrame):
        super().__init__(parent)

        self.main_window = parent.window()
        self.WIDTH_MODEL = 790
        self.HEIGHT_MODEL = 688
        self.setFixedSize(790, 688)

        self.setWindowFlag(Qt.WindowType.FramelessWindowHint)
        self.main_layout = QVBoxLayout()
        self.main_layout.setSpacing(0)
        self.main_layout.setContentsMargins(0,0,0,0)

        self.setLayout(self.main_layout)
        self.main_frame = QFrame(self)
        self.main_frame.setStyleSheet("background-color: green; border-radius: 20px")
        self.layout_main_frame = QHBoxLayout()
        self.main_frame.setLayout(self.layout_main_frame)
        
        self.header_frame = QFrame(self)
        self.header_frame.setStyleSheet("background-color: black")
        self.header_frame.setFixedHeight(36)
        self.layout_header = QHBoxLayout()
        self.header_frame.setLayout(self.layout_header)
        

        self.main_layout.addWidget(self.header_frame)
        self.main_layout.addWidget(self.main_frame)

        path_cross = os.path.abspath(os.path.join(__file__, "..", "..", "assets","images","cross.png"))
        self.button = QPushButton(self.header_frame)
        self.button.setFixedSize(24, 24)
        # Устанаыливает размер картинки под размер кнопки
        self.button.setIconSize(self.button.size())
        # Устанавливаем(накладываем) картинку на кнопку
        self.button.setIcon(QIcon(path_cross))
        self.layout_header.addWidget(self.button)
        self.button.clicked.connect(self.close)

        self.swg_image = QSvgWidget(parent= self.main_frame)
        self.swg_image.load(os.path.abspath(os.path.join(__file__, "..", "..", "assets", "images", "icon.svg")))
        self.layout_main_frame.addWidget(self.swg_image)

        coords = (50.45205145776175, 30.50042416456522)
        map = folium.Map(location=coords)

        web_view = QWebEngineView(parent=self.main_frame)
        web_view.setFixedSize(400, 400)
        self.layout_main_frame.addWidget(web_view)

        data = io.BytesIO()

        map.save(outfile=data, close_file=False)
        data_value = data.getvalue()
        web_view.setHtml(data_value.decode())



    def show(self):
        width_screen = self.main_window.width()
        height_screen = self.main_window.height()
        self.move(
            self.main_window.x() + (width_screen // 2) - (self.WIDTH_MODEL // 2),
            self.main_window.y() + (height_screen // 2) - (self.HEIGHT_MODEL // 2),
        )
        self.exec()

    
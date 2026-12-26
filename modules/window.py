from PyQt6.QtWidgets import QLabel, QMainWindow,QFrame ,QHBoxLayout, QPushButton, QVBoxLayout
from PyQt6.QtCore import Qt
from modules.app import app 
import requests, os, json
from PyQt6.QtCore import pyqtSignal
from modules.api import WeatherApi
from modules.base_frame import BaseFrame
import pyqtgraph as pg


class MainWindow(QMainWindow):
    loaded = pyqtSignal() 
    def __init__(self):
        super().__init__()

        self.WIDTH_WINDOW = 1024
        self.HEIGHT_WINDOW  = 800

        # получаем обьект экрана
        primary_screen = app.primaryScreen()
        # получаем размеры экрана
        screen_size = primary_screen.size()
        # получаем ширину экрана
        width_screen = screen_size.width()
        # получаем высоту экрана
        height_screen = screen_size.height()


        self.setGeometry(
            (width_screen // 2) - (self.WIDTH_WINDOW // 2), 
            (height_screen // 2) - (self.HEIGHT_WINDOW // 2), 
            self.WIDTH_WINDOW, 
            self.HEIGHT_WINDOW
        )
        
        self.frame_0 = BaseFrame(
            parent= self, 
            color = "red", 
            height = self.HEIGHT_WINDOW,  
            width = self.WIDTH_WINDOW, 
            layout_class = QHBoxLayout)
        

        self.api = WeatherApi()



        graph = pg.PlotWidget(parent = self.frame_0)
        graph.setFixedSize(400,350)
        self.frame_0.frame_layout.addWidget(graph)
        hours_x = [18, 19, 20, 21, 22, 23]
        temp_y = [20, 21, 2, 23, 4, 25]
        graph.plot(
            hours_x, 
            temp_y,
            symbol = "star",
            symbolSize = 50,
            symbolBrush = "green",
            pen = pg.mkPen("white", width = 10)
            )
        graph.setMouseEnabled(x = False , y = False)
        graph.setMenuEnabled(False)
        graph.setTitle(
            "<b>Прогноз погоды</b>"
        )
        graph.setLabel(
            "left",
            "temperature",
            units = "C"
        )
        graph.showGrid(x = True , y = False , alpha = 0.9)
        




main_window = MainWindow()
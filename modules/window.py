from PyQt6.QtWidgets import QLabel, QMainWindow,QFrame ,QHBoxLayout, QPushButton, QVBoxLayout
from PyQt6.QtCore import Qt
from modules.app import app 
import requests, os, json
import dotenv
from PyQt6.QtCore import pyqtSignal
from modules.api import WeatherApi
from modules.base_frame import BaseFrame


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
        

        self.button = QPushButton(parent=self.frame_0)
        self.button.clicked.connect(self.get_data)
        self.api = WeatherApi()
        
        self.loaded.connect(self.show_data)
        

    
    def get_data(self):
        city_name = "Dnipro"
        self.api.request_curent_weather(city_name, "data.json")
        self.loaded.emit()

    def show_data(self):

        self.frame_1 =BaseFrame(parent= self.frame_0, color = "gray", layout_class = QVBoxLayout)
    
        
        path_data = os.path.join(__file__,"..","..","static","data.json")
        path_data = os.path.abspath(path_data)
        with open(path_data, "r") as file:
            data = json.load(file)
            
        self.temp = data["main"]["temp"]
        print(data["weather"][0]["description"])
        
        self.frame_0.frame_layout.addWidget(self.frame_1)
        self.temp_lable = QLabel(f"{self.temp}",self.frame_1)
        self.frame_1.frame_layout.addWidget(self.temp_lable)



main_window = MainWindow()
from PyQt6.QtWidgets import QLabel, QMainWindow,QFrame ,QHBoxLayout, QPushButton, QVBoxLayout
from PyQt6.QtCore import Qt
from modules.app import app 
import requests, os, json
import dotenv
from PyQt6.QtCore import pyqtSignal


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
        self.frame_0 = QFrame(parent= self)
        self.frame_0.setStyleSheet("background-color: pink")
        self.frame_0.setFixedSize(1024,800)
        self.horizonal_layout = QHBoxLayout()
        self.frame_0.setLayout(self.horizonal_layout)

        self.button = QPushButton(parent=self.frame_0)
        self.button.clicked.connect(self.get_data)
        
        
        self.loaded.connect(self.show_data)
        

    
    def get_data(self):
        dotenv.load_dotenv()
        city_name = "Dnipro"
        API_key = os.getenv("API_KEY")
        response = requests.get(f"https://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={API_key}&units=metric")
        data = response.json()

        path = os.path.abspath(os.path.join(__file__, "..", "..", "static", "data.json"))

        with open(path, "w") as file:
            json.dump(data, file, indent= 4)
        self.loaded.emit()

    def show_data(self):
        self.frame_1 = QFrame()
        self.frame_1.setStyleSheet("background-color : Gray")
        self.layout_1 = QVBoxLayout()
        self.frame_1.setLayout(self.layout_1)
        path_data = os.path.join(__file__,"..","..","static","data.json")
        path_data = os.path.abspath(path_data)

        with open(path_data, "r") as file:
            data = json.load(file)
            
        self.temp = data["main"]["temp"]
        print(data["weather"][0]["description"])
        

        # Создать лейбл в котором написано температура и вставлена переменная с температурой
        # добавить лейбл в леяут
        # добавить фрейм в основной леяут
        self.horizonal_layout.addWidget(self.frame_1)
        self.temp_lable = QLabel(f"{self.temp}",self.frame_1)
        self.layout_1.addWidget(self.temp_lable)



main_window = MainWindow()
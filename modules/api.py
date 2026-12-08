import os, dotenv, requests
import json

class WeatherApi():
    def __init__(self):
        dotenv.load_dotenv()
        self.api_key = os.getenv("API_KEY")
        
    def request_curent_weather(self, city: str, file_name: str): 
        self.city_name = city
        response = requests.get(f"https://api.openweathermap.org/data/2.5/weather?q={self.city_name}&appid={self.api_key}&units=metric")
        data = response.json()
        
        path = os.path.abspath(os.path.join(__file__, "..", "..", "static", file_name))
        with open(path, "w") as file:
            json.dump(data, file, indent=4)

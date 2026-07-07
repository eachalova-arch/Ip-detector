import os
import requests
import json
import io

from dotenv import load_dotenv

load_dotenv()

token = os.getenv("YANDEX_DISK_TOKEN")

class YandexDisk:
    base_url = "https://cloud-api.yandex.net/v1/disk"

    def __init__(self, token):
        self.headers = {"Authorization": f"OAuth {token}"}

    def create_folder(self, folder_name):
        response = requests.put(f"{self.base_url}/resources",
                                params={"path": folder_name},
                                headers=self.headers)
        return response.status_code

    def delete_folder(self, folder_name):
        response = requests.delete(f"{self.base_url}/resources",
                                params={"path": folder_name},
                                headers=self.headers)
        return response.status_code

    def upload_file(self, folder_name, file_path):
        url_str = requests.get(f"{self.base_url}/resources/upload/",
                                params={"path": f"{folder_name}", "overwrite": True},
                                headers=self.headers)
        response = requests.put(url_str.json()['href'],
                                params={"path": f"{file_path}"},
                                headers=self.headers)

        return response.status_code

yd = YandexDisk(token)

#Создаем папку на Яндекс Диске
code = yd.create_folder("test_folder")
if code in {201, 409}:
    print("Folder created successfully")
else:
    print("Error creating folder: " + str(code))

#Получаем ip адрес https://api.ipify.org/?format=json
ip = requests.get("https://api.ipify.org/?format=json").json()["ip"]
#print(ip)

#Получаем информацию о городе https://ipinfo.io/188.242.138.63/json
city = requests.get(f"https://ipinfo.io/{ip}/json").json()["city"]
#print(city)

#Сохраняем информацию в файл на Яндекс Диск
data = json.dumps({'ip': ip, 'city': city})
file_stream = io.BytesIO(data.encode('utf-8'))
code = yd.upload_file(f"test_folder/{city}.json", file_stream)

if code in {201, 202, 409}:
    print("File created successfully")
else:
    print("Error creating file: " + str(code))

#Удаляем папку на Яндекс Диске
#code = yd.delete_folder("test_folder")
#if code in {200, 204}:
#   print("Folder deleted successfully")
#else:
#    print("Error deleting folder: " + str(code))


import os
import requests
import json
import io
from datetime import datetime

from dotenv import load_dotenv

load_dotenv()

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

    def get_file_url(self, folder_name):
        file_url = requests.get(f"{self.base_url}/resources/upload/",
                               params={"path": f"{folder_name}", "overwrite": True},
                               headers=self.headers)
        if file_url.status_code != 200:
            return None
        else:
            return file_url.json()['href']

    def upload_file(self, folder_name: str, file_name: str, data):
        #local_filename = f"temp_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"

        #try:
        #    with open(local_filename, 'w', encoding='utf-8') as f:
        #        json.dump(data, f) #, ensure_ascii=False, indent=2, default=str)
        #except Exception as e:
        #    print(f"Error creating file: {e}")
        #    return 404

        #Создаем папку на Яндекс Диске
        code = self.create_folder(folder_name)
        if code in {201, 409}:
            print("Folder created successfully")
        else:
            print("Error creating folder: " + str(code))
            return None

        #Сохраняем информацию в файл на Яндекс Диск
        file_url = self.get_file_url(f"{folder_name}/{file_name}")
        if not file_url:
            return None
        #with open(local_filename, 'r') as f:
        #    response = requests.put(file_url,
        #                        files={'file': f},
        #                        headers=self.headers)
        #    return response.status_code
        file_stream = io.BytesIO(data.encode('utf-8'))
        response = requests.put(file_url,
                                files={'file': file_stream},
                                headers=self.headers)
        return response.status_code

def get_ip():
    #Получаем ip адрес https://api.ipify.org/?format=json
    return requests.get("https://api.ipify.org/?format=json").json()["ip"]

def get_city(ip):
    #Получаем информацию о городе https://ipinfo.io/188.242.138.63/json
    return requests.get(f"https://ipinfo.io/{ip}/json").json()["city"]

def main():

    token = os.getenv("YANDEX_DISK_TOKEN")

    yd = YandexDisk(token)

    ##Создаем папку на Яндекс Диске
    #code = yd.create_folder("test_folder")
    #if code in {201, 409}:
    #    print("Folder created successfully")
    #else:
    #    print("Error creating folder: " + str(code))

    #Получаем ip адрес
    ip = get_ip()
    #print(ip)

    #Получаем информацию о городе
    city = get_city(ip)
    #print(city)

    #Сохраняем информацию в файл на Яндекс Диск
    data = json.dumps({'ip': ip, 'city': city})
    #file_stream = io.BytesIO(data.encode('utf-8'))
    #code = yd.upload_file(f"test_folder/{city}.json", file_stream)
    code = yd.upload_file("netology", f"{city}.json", data)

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


if __name__ == "__main__":
    main()

import os
import requests
import json
import time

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
        pass

    def delete_file(self, file_path):
        pass

yd = YandexDisk(token)
code = yd.create_folder("test_folder")
if code in {201, 409}:
    print("Folder created successfully")
else:
    print("Folder not created: " + str(code))

code = yd.delete_folder("test_folder")
if code in {200, 204}:
    print("Folder deleted successfully")
else:
    print("Folder not found: " + str(code))


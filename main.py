import os
from dotenv import load_dotenv

load_dotenv()

token = os.getenv("YANDEX_DISK_TOKEN")

print(token)

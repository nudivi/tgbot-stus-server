import os
from dotenv import load_dotenv

# Загружаем переменные из файла .env
load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = int(os.getenv("ADMIN_ID", 0))

if not TOKEN or not ADMIN_ID:
    print("ОШИБКА: Токен или ID администратора не найдены в файле .env!")
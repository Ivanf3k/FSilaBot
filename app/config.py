import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    BOT_TOKEN = os.getenv('BOT_TOKEN', '')
    ADMIN_IDS = []

    @classmethod
    def init(cls):
        # Парсим ID админов
        admin_ids_str = os.getenv('ADMIN_IDS', '')
        if admin_ids_str:
            cls.ADMIN_IDS = [int(id_.strip()) for id_ in admin_ids_str.split(',') if id_.strip().isdigit()]

    @classmethod
    def validate(cls):
        if not cls.BOT_TOKEN:
            print("❌ ОШИБКА: BOT_TOKEN не установлен в .env файле")
            print("1. Откройте Telegram")
            print("2. Найдите @BotFather")
            print("3. Создайте бота: /newbot")
            print("4. Скопируйте токен")
            print("5. Вставьте в .env файл")
            return False
        return True


# Инициализируем конфиг
Config.init()
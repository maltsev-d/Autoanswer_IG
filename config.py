# config.py

from dotenv import load_dotenv
import os

load_dotenv()


TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
USERNAME = os.getenv("USERNAME")
PASSWORD = os.getenv("PASSWORD")
SESSION_ID = os.getenv("SESSION_ID")

AUTO_RESPONSES = {
    "привет": "Привет! Добро пожаловать в AI Bots Studio 🤖 Чем можем помочь?",
    "цена": "Наши тарифы и услуги здесь 👉 https://t.me/ai_bots_studio"
}
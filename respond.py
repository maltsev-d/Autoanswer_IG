from instagrapi import Client
from config import SESSION_ID, AUTO_RESPONSES
from excel_log import log_new_user, log_message
from datetime import datetime
import json, os

WELCOME_MESSAGE = "Добро пожаловать в AI Bots Studio 🤖 Чем можем помочь? Наши тарифы и услуги здесь 👉 https://t.me/ai_bots_studio"
PROCESSED_FILE = "processed_users.json"

# Загружаем обработанных пользователей
if os.path.exists(PROCESSED_FILE) and os.path.getsize(PROCESSED_FILE) > 0:
    with open(PROCESSED_FILE, "r", encoding="utf-8") as f:
        processed_users = set(json.load(f))
else:
    processed_users = set()

def save_processed():
    with open(PROCESSED_FILE, "w", encoding="utf-8") as f:
        json.dump(list(processed_users), f)

def handle_messages():
    cl = Client()
    try:
        cl.login_by_sessionid(SESSION_ID)
        print("✅ Успешный логин через SESSION_ID")
    except Exception as e:
        print(f"❌ Ошибка логина через SESSION_ID: {e}")
        return

    threads = cl.direct_threads(amount=20)
    print(f"📥 Найдено диалогов: {len(threads)}")

    for thread in threads:
        last_msg = thread.messages[0]
        sender_id = last_msg.user_id
        text = (last_msg.text or "").strip()

        # Получаем username и имя
        try:
            user_info = cl.user_info_by_user_id(sender_id)
            username = user_info.username if user_info else f"id_{sender_id}"
            full_name = user_info.full_name if user_info else ""
        except:
            username = f"id_{sender_id}"
            full_name = ""

        print(f"\n🔹 Диалог: {username} ({sender_id})")
        print(f"   └ Сообщение: {text}")

        # Проверяем, новый ли пользователь
        is_new_user = sender_id not in processed_users

        # 1️⃣ Новый пользователь: логируем + приветствие
        if is_new_user:
            log_new_user(
                date=datetime.now().strftime("%Y-%m-%d %H:%M"),
                name=full_name,
                nick=username,
                user_id=sender_id,
                message=text,
                bot_reply=WELCOME_MESSAGE
            )
            try:
                cl.direct_send(WELCOME_MESSAGE, [sender_id])
                print(f"✉️ Приветственное сообщение отправлено {username}")
            except Exception as e:
                print(f"❌ Ошибка при отправке приветственного сообщения: {e}")

            processed_users.add(sender_id)
            save_processed()
            # Новый пользователь получает только приветствие, ключи не проверяем
            continue

        # 2️⃣ Старые пользователи: проверка ключей AUTO_RESPONSES
        replied = False
        for key in AUTO_RESPONSES:
            if key.lower() in text.lower():
                reply = AUTO_RESPONSES[key]
                try:
                    cl.direct_send(reply, [sender_id])
                    print(f"✉️ Ответ по ключу '{key}' отправлен: {reply}")
                    log_message(username, sender_id, text, reply)
                    replied = True
                except Exception as e:
                    print(f"❌ Ошибка при отправке ответа: {e}")
                break

if __name__ == "__main__":
    handle_messages()

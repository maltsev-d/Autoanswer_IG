import openpyxl
import os
from datetime import datetime

EXCEL_FILE = "users.xlsx"

# Логируем нового пользователя
def log_new_user(date, name, nick, user_id, message, bot_reply=None):
    if os.path.exists(EXCEL_FILE):
        wb = openpyxl.load_workbook(EXCEL_FILE)
        ws = wb.active
    else:
        wb = openpyxl.Workbook()
        ws = wb.active
        ws.append(["Дата", "Имя", "Ник", "ID", "Сообщение", "Ответ бота"])

    ws.append([date, name, nick, user_id, message, bot_reply])
    wb.save(EXCEL_FILE)

# Логируем обычные сообщения и ответы по ключам
def log_message(nick, user_id, message, bot_reply):
    if os.path.exists(EXCEL_FILE):
        wb = openpyxl.load_workbook(EXCEL_FILE)
        ws = wb.active
    else:
        wb = openpyxl.Workbook()
        ws = wb.active
        ws.append(["Дата", "Имя", "Ник", "ID", "Сообщение", "Ответ бота"])

    ws.append([datetime.now().strftime("%Y-%m-%d %H:%M"), "", nick, user_id, message, bot_reply])
    wb.save(EXCEL_FILE)

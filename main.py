import os
import time
from datetime import date, datetime
from pathlib import Path
from colorama import Fore, Back


target_dir = "./Backup_virtual_servers"

def current_date_func():
    current_date = date.today().strftime("%d/%m/%Y")
    return current_date


def check_exist_file():
    date_format = "%d/%m/%Y"
    current_date = current_date_func()

    for root, dirs, files in os.walk(target_dir):
        for file_name in files:
            # Соединяем путь к папке и имя файла
            full_path = os.path.join(root, file_name)
            dtf = os.path.getmtime(full_path)
            date_of_file = datetime.fromtimestamp(dtf).strftime("%d/%m/%Y")
            d1 = time.mktime(time.strptime(date_of_file, date_format))
            d2 = time.mktime(time.strptime(current_date, date_format))
            difference_days = int((d2 - d1) / 86400)
            if difference_days > 2:
                print(Fore.LIGHTRED_EX + f"[-]{full_path} DAY => {difference_days}!!!!")
            else:
                 print(Fore.LIGHTGREEN_EX + f"[+]{full_path} DAYS => {difference_days}")



check_exist_file()

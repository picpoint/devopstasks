import os
from datetime import date, datetime
from pathlib import Path
from colorama import Fore, Back


target_dir = "./Backup_virtual_servers"

def current_date_func():
    current_date = date.today()
    return current_date


def check_exist_file():
    current_date = current_date_func()

    for folder in os.listdir(target_dir):
        if not os.listdir(f"{target_dir}/{folder}"):
            print(Fore.RED + f"[-]Folder {folder} is empty")
        else:
            print(Fore.GREEN + f"[+]Folder {folder} has file!")



result = check_exist_file()
print(result)
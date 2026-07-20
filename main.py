import os
from datetime import date, datetime
path_to_file = "passwd.txt"

def current_date_func():
    current_date = date.today()
    return current_date


def check_exist_file():
    current_date = current_date_func()
    mtime = os.stat(path_to_file)
    file_date = datetime.fromtimestamp(mtime.st_mtime).strftime("%Y-%m-%d")
    return file_date



result = check_exist_file()
print(result)
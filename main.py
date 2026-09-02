import os

FOLDER = "muz"

def rename_file_func(folder):
    try:
        files = os.listdir(folder)
    except Exception as err:
        print(f"[-] ERROR -> {err}")
        return None
    try: 
        for fl in files:
            new_name = fl[:-18]
            new_name = new_name + ".mp3"
            print(f"OLD NAME:{fl}, NEW NAME:{new_name}")
            os.rename(f"{folder}/{fl}", f"{folder}/{new_name}")
    except FileNotFoundError as err:
        print(f"[-] ERROR -> {err}")


rename_file_func(FOLDER)
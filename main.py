import os

FOLDER = "muz"

def rename_file_func(folder):
    files = os.listdir(folder)
    print(files)
    for fl in files:
        new_name = fl[:-18]
        new_name = new_name + ".mp3"
        print(f"OLD NAME:{fl}, NEW NAME:{new_name}")
        os.rename(f"{folder}/{fl}", f"{folder}/{new_name}")


rename_file_func(FOLDER)
import subprocess


"""
создать пользователя {user}
назначить пользователю группу {group}
назначить домашнюю директорию {/home/user}
назначить оболочку {/bin/bash}
"""
def create_user_func():
    user = input("Enter username: ")
    home_shell = input("Enter shell of user: ")
    group_user = input("Enter group for user: ")
    shell_command1 = f"sudo useradd -m -s {home_shell} {user}"
    subprocess.run(shell_command1, shell=True, check=True)
    shell_command2 = f"sudo usermod -aG {group_user} {user}"
    subprocess.run(shell_command2, shell=True, check=True)


create_user_func()
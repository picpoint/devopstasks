import subprocess


"""
создать пользователя {user}
назначить домашнюю директорию {/home/user}
назначить пользователю группу {group}
назначить оболочку {/bin/xxx}
"""
def create_user_func():
    user = input("Enter username: ")
    home_shell = input("Enter shell of user: ")
    group_user = input("Enter group for user: ")
    shell_command = f"useradd -m -s {home_shell} {user}"
    subprocess.run(shell_command, shell=True, check=True)
    shell_command = f"groupadd {group_user}"
    subprocess.run(shell_command, shell=True, check=True)
    shell_command = f"usermod -aG {group_user} {user}"
    subprocess.run(shell_command, shell=True, check=True)


create_user_func()

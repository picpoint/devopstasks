from colorama import init, Fore, Style

ip = input("Enter IP address: ")

def check_ip(ip_addr):
    lst_ip_addr = ip_addr.split(".")
    count = 0
    try:
        for i in lst_ip_addr:
            count += 1
            if int(i) > 255 or int(i) < 0:
                return (f"{Fore.RED}[!]Error value in {count} octet: -> {str(i)} {Style.RESET_ALL}")        
        return (f"{Fore.GREEN}[+]CORRECT IP: {str(ip_addr)}{Style.RESET_ALL}")
    except BaseException as err:
        return f"{Fore.RED}[!]INCORRECT FORMAT -> {err}"


result = check_ip(ip)
print(result)
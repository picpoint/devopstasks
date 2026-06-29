# Генерация пароля: 4 случайные буквы (верхний регистр) + 4 цифры + 2 спецсимвола из !@#$%. 
# Программа должна выводить пароль и проверять, что в нём нет повторяющихся символов подряд 
# (например, AA — плохо).

# Требования к паролю:
# +++4 случайные буквы (A-Z, только заглавные)
# +++4 случайные цифры (0-9)
# +++2 случайных спецсимвола из набора !@#$%
# +++Перемешать все символы (не просто буквы+цифры+символы подряд)
# Проверить что нет двух одинаковых символов подряд (например, AA, 11, !!)
# Если есть повторения — сгенерировать пароль заново (максимум 10 попыток)

# Примеры:
# text
# Выход: A7K#9P2M!4
# Выход: QW3%6R8T@1

# Требования к решению (DevOps-style):
# Поддержка аргументов командной строки для настройки длины:
# --letters (количество букв, по умолчанию 4)
# --digits (количество цифр, по умолчанию 4)
# --symbols (количество спецсимволов, по умолчанию 2)
# Использовать random или secrets (для криптографической безопасности)
# Вывод только пароля (без лишних сообщений) — чтобы легко использовать в скриптах
# Возможность указать -n или --count для генерации нескольких паролей
import sys
import random

letters = 'abcdefghijklmnopqrstuvwxyz'
numbers = '1234567890'
spechial_symbols = '!@#$%^&*()'


def upper_letters_generate(ltr, counter=4):
    res_str = ''
    lenght_ltr = len(ltr)
    for i in range(counter):
        random_symbol = random.randint(0, lenght_ltr - 1)
        res_str = res_str + ltr[random_symbol].upper()
    return res_str

def lower_letters_generate(ltr, counter=4):
    res_str = ''
    lenght_ltr = len(ltr)
    for i in range(counter):
        random_symbol = random.randint(0, lenght_ltr - 1)
        res_str = res_str + ltr[random_symbol]
    return res_str

def numbers_generate(ltr, counter=4):
    numbs = ""
    for i in range(1, counter + 1):
        rand_index = random.randint(1, len(ltr))
        numbs = numbs + ltr[rand_index - 1]        
    return numbs

def spec_symbol_generate(lrt, counter=4):
    strng = ""
    lenght_string = len(lrt)
    for i in range(1, counter + 1):
        random_index = random.randint(1, lenght_string)
        strng = strng + lrt[random_index - 1]
    return strng



def password_generate():
    args = sys.argv
    res_str = ''
    up_letters = upper_letters_generate(letters)
    lw_letters = lower_letters_generate(letters)
    nmbrs = numbers_generate(numbers)
    s_symbol = spec_symbol_generate(spechial_symbols)
    res_str = up_letters + lw_letters + nmbrs + s_symbol
    res_list = list(res_str)
    random.shuffle(res_list)
    out_result = ''.join(res_list)
    return out_result


def chek_repeat_symbol():
    pass_string = password_generate()
    len_str = len(pass_string)
    current_symbol = ""
    previous_symbol = ""
    
    for i in pass_string:
        current_symbol = i
        previous_symbol = current_symbol    
        

    print(pass_string)
    # return pass_string


out = chek_repeat_symbol()
print(out)
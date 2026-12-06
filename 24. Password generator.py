import random


def validate_cnt_len_pass():
    while True:
        num_str = input().strip()

        if num_str == '':
            print('Ошибка. Введите целое число')
            continue
        if not num_str.isdigit():
            print('Ошибка. Введите целое число')
            continue
        num = int(num_str)

        if num < 1:
            print('Ошибка. Введите положительное число больше 1')
            continue

        return num


def validate_yes_no():
    while True:
        st = input().strip().lower()

        if st == '' or st not in ['д', 'н']:
            print('Ошибка. Введите д или н')
            continue

        return st


def input_information():

    digits = '0123456789'
    lowercase_letters = 'abcdefghijklmnopqrstuvwxyz'
    uppercase_letters = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    punctuation = '!#$%&*+-=?@^_'
    ambiguous_chars = 'il1Lo0O'
    chars = ''

    print('Введите количество паролей для генерации')
    cnt_pass = validate_cnt_len_pass()
    print('Введите дину пароля')
    len_pass = validate_cnt_len_pass()
    print('Включать ли цифры 0123456789? Введите буквы д/н:')
    digit_on = validate_yes_no()
    print('Включать ли прописные буквы ABCDEFGHIJKLMNOPQRSTUVWXYZ? Введите буквы д/н:')
    up_alpha = validate_yes_no()
    print('Включать ли строчные буквы abcdefghijklmnopqrstuvwxyz? Введите буквы д/н:')
    low_alpha = validate_yes_no()
    print('Включать ли символы !#$%&*+-=?@^_ ? Введите буквы д/н:')
    symbols = validate_yes_no()
    print('Исключать ли неоднозначные символы il1Lo0O ? Введите буквы д/н:')
    ambiguous_symbols = validate_yes_no()

    if digit_on == 'д':
        chars += digits

    if up_alpha == 'д':
        chars += uppercase_letters

    if low_alpha == 'д':
        chars += lowercase_letters

    if symbols == 'д':
        chars += punctuation

    if ambiguous_symbols == 'д':
        for i in ambiguous_chars:
            chars = chars.replace(i, '')

    if chars == '':
        print('Ошибка. Символы не выбраны')
        return []

    passwords = []

    while cnt_pass != 0:
        generated_pass = ''
        for _ in range(1, len_pass + 1):
            generated_pass += random.choice(chars)

        passwords.append(generated_pass)
        cnt_pass -= 1

    return passwords


print(*input_information(), sep='\n')

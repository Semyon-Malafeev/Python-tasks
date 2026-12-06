import random

# Количество попыток
trying = 6

print('ДОБРО ПОЖАЛОВАТЬ В УГАДАЙКУ!')
print()


# Ввод верхней границы угадываемого числа

def max_guess_input():
    print('Введите верхнюю границу для загадываемого числа:')

    while True:
        st = input().strip()

        if st == '':
            print('Ошибка. Введите число.')
            continue

        if not st.isdigit():
            print('Ошибка. Введите целое число')
            continue

        up_border = int(st)

        if up_border < 2:
            print('Ошибка. Введите положительное число не меньше 2.')
            continue

        return up_border


# Проверка введенного числа (num)

def validation_num():
    print('Введите число:')

    while True:
        st = input().strip()

        if st == '':
            print('Ошибка. Введите число.')
            continue

        if not st.isdigit():
            print('Ошибка. Введите целое число')
            continue

        num = int(st)

        if num < 1 or num > up_border:
            print(f'Ошибка. Введите целое число от 1 до {up_border}')
            continue

        return num


# Окончание в слове попыток

def ending(n):
    if n % 10 == 1:
        return 'попытку'

    if n % 10 in [2, 3, 4]:
        return 'попытки'

    return 'попыток'


# Основная функция угадывания числа

def num_guess(num):
    # print(random_num)
    random_num = random.randint(1, up_border)

    # счетчик попыток
    cnt = 1

    while num != random_num:
        if num > random_num:
            print(f'Ваше число {num} БОЛЬШЕ загаданного,')
            print('попробуйте еще раз!')
            print()

        elif num < random_num:
            print(f'Ваше число {num} МЕНЬШЕ загаданного,')
            print('попробуйте еще раз!')
            print()

        if cnt == trying:
            print()
            print('       game over')
            print()
            print(f'Вы использовали все {trying} попыток')
            print(f'Загаданное число {random_num}')
            return

        print(f'Вы использовали {cnt} {ending(cnt)}, осталось {trying - cnt}')

        cnt += 1
        num = validation_num()

    if cnt == 2:
        print(f'Вы угадали cо {cnt}-й попытки! Вы молодец!')
    else:
        print(f'Вы угадали c {cnt}-й попытки! Вы молодец!')


up_border = max_guess_input()
num = validation_num()

while True:
    num_guess(num)

    print()
    print('****************************************')
    print()
    print('Сыграем еще или нажмите Ctrl+C, для выхода')
    print()

    up_border = max_guess_input()
    num = validation_num()

import random

trying = 6
print('Добро пожаловать в игру УГАДАЙКА!')
print()
print('Число уже загадано, от 1 до 100.')
print(f'У вас есть {trying} попыток.')
print('Попробуйте отгадать его. ')
print()
print('Введите число:')


def validation_num():
    while True:
        st = input().strip()
        if st == ' ':
            print('Ошибка. Введите число.')
            continue
        if not st.isdigit():
            print('Ошибка. Введите целое число')
            continue
        num = int(st)
        if num < 1 or num > 100:
            print('Ошибка. Введите целое число от 1 до 100')
            continue
        return num


def num_guess(num, random_num):
    cnt = 1

    while num != random_num:

        if num > random_num:
            print(f'Ваше число {num} больше загаданного')
            print('попробуйте еще раз!')
        elif num < random_num:
            print(f'Ваше число {num} меньше загаданного')
            print('попробуйте еще раз!')

# колличество попыток
        if cnt == trying:
            print()
            print('       game over')
            print()
            print(f'Вы использовали все {trying} попыток')
            print(f'Загаданное число {random_num}')
            return
        
        cnt += 1
        print(f'Вы использовал {cnt - 1} попыток')
        num = validation_num()

    if cnt == 2:
        print(f'Вы угадали cо {cnt}-й попытки! Вы молодец!')
    else:
        print(f'Вы угадали c {cnt}-й попытки! Вы молодец!')


random_num = random.randint(1, 100)
# print(random_num)

num = validation_num()
num_guess(num, random_num)

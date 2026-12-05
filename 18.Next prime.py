"""Напишите функцию get_next_prime(num), которая принимает в качестве 
аргумента натуральное число num и возвращает первое простое число, большее числа num.

Примечание 1. Используйте функцию is_prime() из предыдущей задачи.
Примечание 2. Приведённый ниже код:

print(get_next_prime(6))
print(get_next_prime(7))
print(get_next_prime(14))
                  
должен выводить:

7
11
17"""

def is_prime(num):
    cnt = 0
    if num == 1:
        return False
    else:
        for i in range(1, num + 1):
            if num % i == 0:
                cnt += 1
        return cnt <= 2

def get_next_prime(num):
    while is_prime(num + 1) is not True:
        num += 1
    return num + 1

num = int(input())
print(get_next_prime(num))

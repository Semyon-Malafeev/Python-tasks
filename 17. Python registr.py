"""Напишите функцию convert_to_python_case(text), которая принимает в качестве 
аргумента строку в «верблюжьем регистре» и преобразует его в «змеиный регистр».

Примечание 1. Почитать подробнее о стилях именования можно по ссылке.
Примечание 2. Приведённый ниже код:

print(convert_to_python_case('ThisIsCamelCased'))
print(convert_to_python_case('IsPrimeNumber'))
                 
должен выводить:

this_is_camel_cased
is_prime_number"""

def convert_to_python_case(text):

    text = text[0].lower() + text[1:]
    arr1 = []
    arr = [i for i in text]
    
    for i in text:
        if i.islower() or i.isdigit():
            arr1 += i
        else:
            i = '_' + i.lower()    
            arr1 += i
        
        arr1 = ''.join(arr1)
    return arr1
    
text = input()

print(convert_to_python_case(text))

"""BEEGEEK наконец-то открыл свой банк, в котором используются специальные 
банкоматы с необычным паролем.

Действительный пароль BEEGEEK банка имеет вид a:b:c, где a, b и c – 
натуральные числа. Поскольку основатель BEEGEEK фанатеет от математики, 
то он решил:

число a – должно быть палиндромом;
число b – должно быть простым;
число c – должно быть чётным.
Напишите функцию is_valid_password(password), которая принимает в качестве 
аргумента строковое значение пароля password и возвращает значение True, если пароль является действительным паролем BEEGEEK банка, или False в противном случае.

Примечание. Приведённый ниже код:

print(is_valid_password('1221:101:22'))
print(is_valid_password('565:30:50'))
print(is_valid_password('112:7:9'))
print(is_valid_password('1221:101:22:22'))

                  
должен выводить:

True
False
False
False"""

def is_valid_password(password):
    flag = True
    cnt = 0

    a = password[:password.find(':')]
    b = password[password.find(':') + 1:password.rfind(':')]
    c = password[password.rfind(':') + 1:]

    if password.count(':') > 2:
        flag = False
    else:    
        b = int(b)
        if b != 1:
            for i in range(1, b + 1):
                if b % i == 0:
                    cnt += 1
        else:
            flag = False
    
        if a != a[::-1]:
            flag = False
    
        elif cnt != 2:
            flag = False

        c = int(c)
        if c % 2 != 0:
            flag = False   
    
    return flag

password = input()
print(is_valid_password(password))

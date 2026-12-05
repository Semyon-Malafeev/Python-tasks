"""Напишите функцию is_password_good(password), которая принимает в качестве 
аргумента строковое значение пароля password и возвращает значение True, 
если пароль является надёжным, или False в противном случае.

Пароль является надёжным, если:
- его длина не менее 8 символов; 
- он содержит как минимум одну заглавную букву (верхний регистр); 
- он содержит как минимум одну строчную букву (нижний регистр);
- он содержит хотя бы одну цифру.
Примечание. Приведённый ниже код:

print(is_password_good('aabbCC11OP'))
print(is_password_good('abC1pu'))
                 
должен выводить:

True
False"""

def is_password_good(password):

    cnt_upper = 0
    cnt_lower = 0
    cnt_digit = 0

    for i in password:    
        if i.isupper():
            cnt_upper += 1
        elif i.islower():
            cnt_lower += 1
        elif i.isdigit():
            cnt_digit += 1

    if len(password) >= 8 and cnt_upper >= 1 and cnt_lower >= 1 and cnt_digit >= 1:
        return True
    else:
        return False

        
password = input()
print(is_password_good(password))

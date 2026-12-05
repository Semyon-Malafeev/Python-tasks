"""Напишите функцию get_last_index(data, value), которая принимает на вход список data
 и некоторое значение value и возвращает индекс последнего вхождения данного значения 
 в список или текст «ERROR!» (без кавычек), если искомое значение отсутствует в списке.

Примечание 1. Если искомое значение встречается в списке только один раз, то нужно 
вернуть индекс этого вхождения.

Примечание 2. Приведённый ниже код:

print(get_last_index(['🦆', '🐝', '🐍', '🐍', '🐝'], '🐝'))
print(get_last_index(['Ross', 'Joey', 'Mike'], 'Ross'))
print(get_last_index(['синий', 'белый', 'фиолетовый'], 'красный'))
             
должен выводить:

4
0
ERROR!"""

def get_last_index(data, value):
    arr = []
    
    if value in data:
    
        for i in range(len(data)):
            if data[i] == value:
                arr.append(i)
        return max(arr)
    
    else:
        return 'ERROR!'

data = eval(input())
value = eval(input())

print(get_last_index(data, value))

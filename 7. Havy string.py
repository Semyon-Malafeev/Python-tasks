"""Под "тяжестью" слова будем понимать сумму кодов по таблице Unicode 
всех символов этого слова. Напишите программу, которая принимает 4 слова 
и находит среди них самое тяжёлое слово. Если самых тяжёлых слов будет 
несколько, то программа должна вывести первое из них."""

sumCount = 0
havyString = ""

for _ in range(4):
    st = input()
    count = 0
    
    for i in st:
        count += ord(i)
        
        if sumCount < count:
            sumCount = count
            havyString = st

print(havyString)

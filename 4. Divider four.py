"""На обработку поступает последовательность из 8 целых чисел. Известно, что вводимые 
числа по абсолютной величине не превышают 1 в 12 степени.Нужно написать программу, которая 
выводит на экран количество делящихся нацело на 4 чисел в исходной последовательности и 
максимальное делящееся нацело на 4 число. Если делящихся нацело на 4 чисел нет, на 
экран требуется вывести «NO» (без кавычек)."""

countDividerFour = 0
maxDividerFour = -10**12
flag = False

for _ in range(1, 9):
    n = int(input())
    
    if n % 4 == 0:
        countDividerFour += 1
        flag = True
        if n > maxDividerFour:
            maxDividerFour = n
    
if flag == True:
    print(countDividerFour)
    print(maxDividerFour)

else:
    print("NO")

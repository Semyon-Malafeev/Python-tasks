"""На обработку поступает последовательность из 4 целых чисел. Известно, что вводимые 
числа по абсолютной величине не превышают 10 в 8 степени. Нужно написать программу, 
которая выводит на экран количество нечётных чисел в исходной последовательности 
и максимальное нечётное число. Если нечётных чисел нет, требуется на экран вывести «NO» (без кавычек)."""


countNotEven = 0
maxNotEven = -10**8
flag = False

for _ in range(4):
    num = int(input())
    if num % 2 != 0:
        flag = True
        countNotEven += 1
        
        if num > maxNotEven:
            maxNotEven = num
if flag == False:
    print("NO")
else:
    print(countNotEven)
    print(maxNotEven)

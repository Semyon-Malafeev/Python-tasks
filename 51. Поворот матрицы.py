"""Поворот матрицы 🔁
Напишите программу, которая поворачивает квадратную матрицу чисел на 90∘
по часовой стрелке.
Формат входных данных:
На вход программе подается натуральное число n – количество строк и
столбцов в матрице, затем элементы матрицы построчно через пробел.
Формат выходных данных:
Программа должна вывести результат на экран, числа должны быть разделены
одним пробелом."""

n = int(input())
matrix = []

for _ in range(n):
    row = [int(x) for x in input().split()]
    matrix.append(row)

for i in range(n):
    for j in range(i + 1, n):
        matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

for i in range(n):
    for j in range(n // 2):
        matrix[i][j], matrix[i][n - j - 1] = matrix[i][n - j - 1], matrix[i][j]


for row in matrix:
    print(*row)

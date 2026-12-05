""" Напишите функцию draw_triangle(fill, base), которая принимает два параметра:
fill – символ заполнитель;
base – величина основания равнобедренного треугольника;
а затем выводит его.
"""
def draw_triangle(fill, base):
    base //= 2
    
    for i in range(base + 2):
        for j in range(i):
            print(fill, end='')
        print()
    
    for z in range(base, 0, - 1):
        for k in range(z):
            print(fill, end='')
        print()

fill = input()
base = int(input())

draw_triangle(fill, base)

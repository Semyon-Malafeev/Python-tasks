"""На вход программе подаётся натуральное число n (n ≥ 2). Затем поступают n 
целых чисел. Напишите программу, которая создаёт из указанных чисел список, 
состоящий из сумм соседних чисел.

На вход программе подаются натуральное число n (n ≥ 2), а затем n целых чисел, каждое на 
отдельной строке."""

arrInput = []
arrOutput = []
n = int(input())

for i in range(1, n + 1):
    arrInput.append(int(input()))

for j in range(0, len(arrInput) - 1):
    arrOutput.append(arrInput[j] + arrInput[j + 1])

print(arrOutput)

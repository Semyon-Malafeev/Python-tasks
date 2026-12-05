a = int(input())
b = int(input())

maxDivider = 0
numMaxDivider = 0

for i in range(a, b + 1):
    sumDivider = 0
    
    for j in range(1, i + 1):
        
        if i % j == 0:
            sumDivider += j
            
        if sumDivider > maxDivider or (sumDivider == maxDivider and i > numMaxDivider):
            maxDivider = sumDivider
            numMaxDivider = i

print(numMaxDivider, maxDivider)

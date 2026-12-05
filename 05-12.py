f = open("9.csv")
n=0
max=0
for line in f:
    parts = line.split(";")
    parts[0] = int(parts[0])
    parts[1] = int(parts[1])
    parts[2] = int(parts[2])
    summa = sum(parts)
    if summa > max:
        n+=1
        max = summa

print(max, n)
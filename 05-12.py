# f = open("9.csv")
# n=0
# ns = 0
# nms=0
# max=0
# for line in f:
#
#     parts = line.split(";")
#     parts[0] = int(parts[0])
#     parts[1] = int(parts[1])
#     parts[2] = int(parts[2])
#     summa = sum(parts)
#     if summa > max:
#         n+=1
#         max = summa
#         nms = ns
#     ns = ns + 1
#
# print(max, n)
# print(nms)

# максимальные суммы
# f = open("9.csv")
#
# summList = []
# for line in f:
#     parts = line.split(";")
#     parts[0] = int(parts[0])
#     parts[1] = int(parts[1])
#     parts[2] = int(parts[2])
#     summList.append(sum(parts))
#
# maxSumma = max(summList)
# if summList.count(maxSumma)>1:
#     for i in range(len(summList)):
#         if summList[i] == maxSumma:
#             print(i)
# else:
#     print("1")


f = open("9.csv")
c = 0 #treugolniki
d = 0

for line in f:
    parts = line.split(";")
    parts[0] = int(parts[0])
    parts[1] = int(parts[1])
    parts[2] = int(parts[2])
    parts = sorted(parts)
    if parts[2] < parts[0]+parts[1]:
        c+=1
        if parts[2]**2 == parts[0]**2 + parts[1]**2:
            d+=1

print(c)
print(d)
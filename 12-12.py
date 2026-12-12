#в строке семь чисел, надо если 3 одинаковых числа, остальные различны, сумма неповт чисел больше суммы повт чисел

f = open("9var01.csv")
n = 1
res = []
for line in f:
    parts = list(map(int, line.split(";")))
    for i in parts:
        sum0 = sum(parts)
        if parts.count(i) == 3 and  parts not in res:
            res.append(parts)
            sum3 = 3*i
            print(sum0, 'сумма всех')
            print(sum3, 'сумма 3 чисел')
            sumn = sum0 - sum3
            print(sumn, 'сумма 4 остальных')
            if sum3 > sumn:
                print(parts, 'подходит')




a = int(input("абонентська плата = "))
b = int(input("включено гігабайтів = "))
c = int(input("ціна за 1 ГБ понад норму = "))
d = int(input("використано гігабайтів = "))
if d > b:
    total = a + (d - b) * c
else:
    total = a
print("Результат = ", total)
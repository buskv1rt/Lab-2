m1 = float(input("M1 = "))
v1 = float(input("V1 = "))
m2 = float(input("M2 = "))
v2 = float(input("V2 = "))
density1 = round(m1 / v1, 1)
density2 = round(m2 / v2, 1)
if density1 > density2:
    print("result =", density1, density2)
elif density2 > density1:
    print("result =", density2, density1)
else:
    print("result =", density1)
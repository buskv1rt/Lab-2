t = int(input("Введіть кількість хвилин, що минула з початку години: "))
if t == 0:
    print("green")
else:
    r = (t - 1) % 6 + 1 
    if r <= 3:
        print("green")
    elif r == 4:
        print("yellow")
    else:
        print("red")
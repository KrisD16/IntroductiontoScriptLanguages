print("Вход: ")
N = int(input("Въведи N: "))
l = []
for i in range(0, N):
    l.append(int(input(f"Въведи число №{i+1}: ")))

d = []
avrg = 0.0
c = 0
if N <= 0:
    print("Невалиден брой")
else:
    for i in range(0, N):
        if l[i] % 3 == 0:
            d.append(l[i])
        if l[i] > 0:
            avrg += l[i]
            c += 1
    avrg /= len(c)

    print("Изход: ")
    print(f"Кратни на 3: {len(d)}")
    print(f"Средно на положителните: {avrg.__round__(2)}")

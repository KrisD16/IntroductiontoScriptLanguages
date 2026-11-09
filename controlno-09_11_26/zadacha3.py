print("Вход: ")
a = int(input("Въведи a: "))
b = int(input("Въведи b: "))
while a < 0 or b < 0:
    if a < 0:
        a = int(input("Въведи a(> 0): "))
    else:
        b = int(input("Въведи b(> 0): "))

if a > b:
    temp = a
    a = b
    b = temp


def sumOwnDividers(num):
    i = 1
    ownDividers = []
    while i < num - 1:
        if num % i == 0:
            ownDividers.append(i)
        i += 1
    total = sum(ownDividers)
    return total


perfectNums = []  # за съвършенни числа
abundantNumsCounter = 0
counter = a
while counter <= b:
    if sumOwnDividers(counter) == counter:
        perfectNums.append(counter)
    if sumOwnDividers(counter) > counter:
        abundantNumsCounter += 1
    counter += 1

print("\nИзход:")
if len(perfectNums) == 0:
    print("Няма", end="")
else:
    print("Съвършенни числа: ", end="")
    for j in range(0, len(perfectNums)):
        print(f"{perfectNums[j]}", end=" ")
print(f"\nИзобилни: {abundantNumsCounter}")

print("Вход")
n = int(input("Въведи n: "))
while n < 5:
    n = int(input("Въведи n(> 5): "))


def isPrime(num):
    i = 2
    while i <= num**0.5:
        if num % i == 0:
            return 0
        i += 1
    return 1


counter = 2
twinPrimeNums = []
twinPrimeNumsCount = 0
while counter + 2 <= n:
    if isPrime(counter) and isPrime(counter + 2):
        twinPrimeNums.append([counter, counter + 2])
        twinPrimeNumsCount += 1
    counter += 1

print("\nИзход: ")
for i in range(0, twinPrimeNumsCount):
    print(f"{twinPrimeNums[i][0]} {twinPrimeNums[i][1]}")
print(f"Брой двойки: {twinPrimeNumsCount}")
print(
    f"Най-голяма двойка: {twinPrimeNums[twinPrimeNumsCount - 1][0]} {twinPrimeNums[twinPrimeNumsCount - 1][1]}"
)

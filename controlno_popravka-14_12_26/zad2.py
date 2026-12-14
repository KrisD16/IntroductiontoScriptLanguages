def total(n: int) -> int:
    total = 0

    for i in range(1, n + 1):
        total += i

    return total


def totalEvenNums(n: int) -> int:
    total = 0

    for i in range(0, n + 1, 2):
        total += i

    return total


def product(n: int) -> int:
    product = 1

    for i in range(1, n + 1):
        product *= i

    return product


def exercise():
    print("Вход:")
    n = int(input("Въведи n: "))

    if n <= 0:
        print("Невалидно число")
        return

    print("\nИзход: ")
    print(f"Сума: {total(n)}")
    print(f"Сума на четните: {totalEvenNums(n)}")
    print(f"Произведение: {product(n)}")


exercise()

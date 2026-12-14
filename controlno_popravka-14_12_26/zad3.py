def exercise():
    print("Вход:")
    k = int(input("Въведи k: "))

    if k <= 0 and k > 10:
        print("Невалидно число")
        return

    print("\nИзход: ")
    evenProductCount = 0
    for i in range(1, 11):
        product = k * i

        if product % 2 == 0:
            evenProductCount += 1

        print(f"{k} x {i} = {product}")

    print(f"Четни резултати: {evenProductCount}")

    total = 0
    for i in range(1, 11):
        total += k * i

    print(f"Сума: {total}")


exercise()

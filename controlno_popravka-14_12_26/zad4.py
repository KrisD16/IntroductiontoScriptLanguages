def avrg(grades: list, ivCount: int) -> float:
    total = 0

    for i in range(len(grades)):
        if grades[i] < 2 or grades[i] > 6:
            continue

        total += grades[i]

    avrg = float(total) / (len(grades) - ivCount - 1)

    return avrg


def exercise():
    grades = []
    index = 0

    print("Вход:")

    aCount = 0
    ivCount = 0

    while 1:
        grades.append(int(input(f"Въведи число №{index + 1}: ")))

        if grades[0] == 0:
            print("Няма оценки")
            return

        if grades[index] == 0:
            break

        if grades[index] < 2 or grades[index] > 6:
            ivCount += 1

        if grades[index] == 6:
            aCount += 1

        index += 1

    print("\nИзход: ")
    if ivCount != 0:
        print("Невалидна оценка")
    print(f"Среден успех: {round(avrg(grades, ivCount), 2)}")
    print(f"Отлични: {aCount}")


exercise()

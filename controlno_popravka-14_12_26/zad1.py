def numsCounter(nums: list) -> list:
    counterArray = [0, 0, 0]

    for i in range(len(nums)):
        if nums[i] > 0:
            counterArray[0] += 1
        elif nums[i] < 0:
            counterArray[1] += 1
        else:
            counterArray[2] += 1

    return counterArray


def exercise():
    n = int(input("Въведи n: "))

    if n <= 0:
        print("Невалиден брой")
        return

    nums = []
    for i in range(n):
        nums.append(int(input(f"Въведи число №{i + 1}: ")))

    numsCount = numsCounter(nums)

    print("\nИзход:")
    print("Броят положителни числа е {}".format(numsCount[0]))
    print("Броят отрицателни числа е {}".format(numsCount[1]))
    print("Броят нули е {}".format(numsCount[2]))


print("Вход:")
exercise()

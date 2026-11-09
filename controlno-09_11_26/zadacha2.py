print("Вход: ")
list_numbers = []
counter = 0
increase = 0
neg = []
while 1:
    list_numbers.append(int(input(f"Въведи число №{counter+1}: ")))
    if list_numbers[counter] == 0:
        if counter == 0:
            print("Няма данни")
        break
    if counter != 0:
        if list_numbers[counter] > list_numbers[counter - 1]:
            increase += 1
    if list_numbers[counter] < 0:
        neg.append(list_numbers[counter])
    counter += 1

percent_negative = len(neg) / counter * 100

print("\nИзход: ")
print(f"Най-малко: {min(list_numbers)}")
print(f"Нараствания: {increase}")
print(f"Отрицателни: {round(percent_negative)}%")

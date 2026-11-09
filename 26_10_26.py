# EXERCISE 1
# i = 0
# words = 0
# marks = 0
# count = 0
# m = list()
# b = -1
# cont = str()

# with open("file_handling_exercises/26_Oct.txt", "w+") as f:
#     f.write(
#         "Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum."
#     )
#     f.seek(0)
#     contents = f.read()
#     while i < len(contents):
#         if contents[i] == " ":
#             words += 1
#             cont += " "
#         elif 33 <= ord(contents[i]) <= 47:
#             marks += 1
#         else:
#             cont += contents[i]
#         i += 1
#     aw = cont.split()
#     for j in range(0, len(aw)):
#         for k in range(1, len(aw)):
#             if aw[j] == aw[k]:
#                 count += 1
#         m.append(count)
#     for n in range(0, len(aw)):
#         if m[n] > b:
#             b = m[n]
#             index = n

# print(words)
# print(marks)
# print(aw[n])

#########################################################################################################################################################

# EXERCISE 2 

name = input("Enter a name:")
grades_num = int(input("Enter the number of grades"))
if grades_num > 1:
    for i in range(0, grades_num):
        grade = list(input("Enter a grade:"))
else:
    grade = list(input("Enter a grade:"))

with open("file_handling_exercises/Oct26.csv", "w"):
    
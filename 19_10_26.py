# FILE HANDLING

# f = open("test.txt")  # in current folder("./test.txt")
# f = open("C:/Users/krisd/Documents/...")
# data = f.read()  # -> string
# lines = f.readlines  # -> list
# print(lines)
# f.close()

# with open("test.txt") as f:
#     data = f.read() # the moment you leave this indented block the file closes itself automatcally

# print(data)

# open("test.txt", "r") # "r", "w", "a", "r+", "w+", "a+"

# EXERCISE 1

# n = int(input("Enter a number: "))
# data = "testing data"

# for i in range(1, n + 1):
#     with open(
#         f"./file_handling_exercises/test_{i}.txt", "w"
#     ) as f:
#         f.write(data)

# for i in range(1, n + 1):
#     with open(
#         f"./file_handling_exercises/test_{i}.txt", "r"
#     ) as f:
#         data = f.read()
#         print(data)

###############################################################################

# FUNCTIONS (1 функция = 1 работа)

# EXERCISE 1 IN FILE HANDLING WITH FUNCTIONS
# def write_files(n: int):  # n :int -> type hint
#     for i in range(n):
#         with open(f"./file_handling_exercises/test_{i}.txt", "w") as f:
#             f.write("Hello")


# n = int(input("Enter n: "))
# write_files(n)


# def sum(*args):  # *args -> list ([3, 4, 5, 8, 9])
#     s = 0
#     for i in args:
#         s += i
#     return s


# t = sum(2, 3)
# q = sum(5, 8, 10, 14, 27, 100)
# print(t, q)


def dltl(n, *args):
    for dlt in args:
        if n % dlt == 0:
            return dlt
    return None


print(dltl(25, *[2, 4, 8, 3, 5, 7]))

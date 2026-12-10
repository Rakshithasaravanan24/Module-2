import math

rows = int(input("Enter the number of rows: "))
for n in range(rows):
    print(" " * (rows - n - 1), end="")
    for k in range(n + 1):
        value = math.factorial(n) // (math.factorial(k) * math.factorial(n - k))
        print(value, end=" ")
    print()

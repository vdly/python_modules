import sys
# n = len(sys.argv)

# print(f"Total number of arguments passed: {n}\n")
# print(f"Name of python script: {sys.argv[0]}\n")
# print("Arguments passed:", end=" ")

# for i in range(1, n):
#     print(sys.argv[i], end=" ")

# sum = 0
# for i in range(1, n):
#     sum += int(sys.argv[i])

# print(f"\n\nResult: {sum}")

import sys

age = 22
if age < 18:
    sys.exit("Age is less than 18")
else:
    print("Age is not less that 18")

n = int(input("Enter the digit: "))
num = n
# count = 0

# while(num > 0):
#     count += 1
#     num = num//10

# print(f"No. of digits in {n} are {count}")

# ------- Alternate method -------
from math import log10

def countDigits(num):
    return int(log10(num) + 1)

print(countDigits(num))
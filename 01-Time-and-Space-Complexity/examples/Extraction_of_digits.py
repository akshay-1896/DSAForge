n = 5873
num = n

while(num > 0):
    last_digit = num%10
    print(f"{last_digit}")
    num = num//10

# print(id(n))
# print(id(num))
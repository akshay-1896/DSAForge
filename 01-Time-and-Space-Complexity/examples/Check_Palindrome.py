# n = int(input("Enter the digit: "))
n = int(input("Enter the number: "))
num = n
result = 0

while(num > 0):
    last_digit = num%10 # ----> 4
    result = result*10 + last_digit
    num = num//10 # 123

if(n == result):
    print(f"{n} is a Palindrome Number")
else:
    print(f"{n} is not a Palindrome Number")

print(result)
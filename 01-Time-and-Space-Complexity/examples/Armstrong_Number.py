n = int(input("Enter the number: "))
num = n
total = 0

# count = 0
# while(num > 0):
#     count += 1
#     num = num//10

# no_of_digits = count
# num = n

no_of_digits = len(str(num))

while(num > 0):
    last_digit = num%10
    total += last_digit**no_of_digits
    num = num//10

if(n == total):
    print(f"{n} is an Armstrong Number")
else:    
    print(f"{n} is not an Armstrong Number")
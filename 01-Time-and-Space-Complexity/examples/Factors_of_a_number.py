n = 20
num = n
result = []

#------ Normal Solution ------

# for i in range(1, num+1):
#     if(num%i == 0):
#         result.append(i)

# print(f"Factors of {n} are : {result}")

#------ Better Solution ------

# for i in range(1, num//2 + 1):
#     if(num%i == 0):
#         result.append(i)
    
# result.append(num)
# print(f"Factors of {n} are : {result}")

#------ Optimal Solution ------

from math import sqrt
for i in range(1, int(sqrt(num)) + 1):
    if num%i == 0:
        result.append(i)
        if num//i != i:
            result.append(num//i)

# print(f"Factors of {n} are : {result}")

# Sorted
result.sort()
print(f"Factors of {n} are : {result}")


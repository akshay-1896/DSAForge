
nums = [1, 2, 2, 3, 4, 6, 3, 7, 8, 2, 1, 6, 5, 7, 8, 9, 0, 9, 0]

#------ Method-1 ------ 

# freq_map = dict()
# freq_map = {}

# for i in range(0, len(nums)):
#     if nums[i] in freq_map:
#         freq_map[nums[i]] += 1
#     else:
#         freq_map[nums[i]] = 1

# print(f"Following is the frequency of every number:")
# for i in freq_map:
#     print(f"{i} ----> {freq_map[i]}")
        
#------ Method-2 ------ 

hash_map = {}

for i in range(0, len(nums)):
    hash_map[nums[i]] = hash_map.get(nums[i], 0) + 1

print(f"Following is the frequency of every number:")
for i in hash_map:
    print(f"{i} ----> {hash_map[i]}")
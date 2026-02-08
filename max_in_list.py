def find_max(nums):
    max_val=nums[0]
    for i in nums:
        if i>max_val:
            max_val=i
    return max_val
print(find_max([1,25,4,4,7]))

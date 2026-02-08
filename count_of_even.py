def count_even(nums):
    count=0
    for i in nums:
        if i%2==0:
            count+=1
    return count
print(count_even([1,5,4,9,7,52]))

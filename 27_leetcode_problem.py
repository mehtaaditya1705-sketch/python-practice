class Solution(object):
    def removeElement(self, nums, val):
        """
        :type nums: List[int]
        :type val: int
        :rtype: int
        """
        count=0
        new_nums=[]
        if not nums:
            return 0

        for i in nums:
            if i!=val:
                new_nums.append(i)
        return len(new_nums)
        
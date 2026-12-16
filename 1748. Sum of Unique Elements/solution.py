class Solution(object):
    def sumOfUnique(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        total =0
        for i in nums:
            if nums.count(i)==1:
                total+=i
              
        return total

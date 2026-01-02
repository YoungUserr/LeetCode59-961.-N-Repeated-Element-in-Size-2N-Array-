class Solution:
    def repeatedNTimes(self, nums):
        count = {}
        
        for num in nums:
            if num in count:
                count[num] += 1
            else:
                count[num] = 1
            
            if count[num] > 1:
                return num
        
        return -1
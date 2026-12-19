class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
 
        groups = []
        seen = set()
        maxSize = 0

        numbers = set(nums)

        for num in numbers:
            if num-1 not in numbers:
                size = 1
                while num+1 in numbers:
                    size += 1
                    num = num+1
                maxSize = max(maxSize,size)
        return maxSize




class Solution:
    def findMin(self, nums: List[int]) -> int:
        
        left = 0
        right = len(nums)-1
        mid = len(nums)//2
        i = 0

        while left < right:
            mid = (left+right)//2
            
            if nums[mid] > nums[right]:
                #Right side has pivot/min 
                left = mid+1
            else:
                right = mid
        
        mid = (left+right)//2
        return nums[mid]






        

        
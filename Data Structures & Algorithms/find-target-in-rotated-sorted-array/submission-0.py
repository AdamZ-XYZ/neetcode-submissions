class Solution:
    def search(self, nums: List[int], target: int) -> int:

        left = 0
        right = len(nums)-1
        mid = len(nums)//2
     
        while left <= right: 
            if nums[mid] == target:
                        return mid
        
            #Identify which half is sorted
            if nums[mid] >= nums[left]: #Left half sorted
                # Is Target in left half?
                if nums[left] <= target < nums[mid]:
                    right = mid-1
                else:
                    left = mid+1
                
            else: # Right half is sorted
                if nums[right] >= target > nums[mid]:
                    left = mid+1
                else: 
                    right = mid-1

            mid = (right+left)//2 
            
        return -1
                        



    






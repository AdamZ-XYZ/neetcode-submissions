class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        
        nums.sort()
        solutions = []

        for i in range(0,len(nums)-2):
            #print(nums[i])
            if i != 0:
                if nums[i] == nums[i-1]:
                    continue
            
            target = 0 - nums[i]
            j = i+1
            k = len(nums)-1

            while j < k:
                if nums[j] + nums[k] < target:
                    j += 1
                elif nums[j] + nums[k] > target:
                    k -= 1
                else: 
                    solutions.append([nums[i],nums[j],nums[k]])
                    j += 1
                    k -= 1

                    while j<k and nums[j-1] == nums[j]:
                        j += 1
                    while j<k and nums[k+1] == nums[k]:
                        k -= 1
            
                    
                
        print(nums)                    
        return solutions   
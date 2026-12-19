class Solution:
    def maxArea(self, heights: List[int]) -> int:
        
        left = 0
        right = len(heights)-1

        solution = min(heights[left],heights[right]) * (right-left)

        while left < right:
            if heights[left] > heights[right]:
                right -= 1
            elif heights[left] < heights[right]:
                left += 1
            else: #stalemate
                left += 1
                            
            solution = max(solution,min(heights[left],heights[right]) * (right-left))
        
        return solution

class Solution:
    def maxProfit(self, prices: List[int]) -> int:

            #Take low
            low = prices[0]
            best = 0

            #take best (low + next) or replace low 
            for i in range(1,len(prices)):
                if prices[i] < low:
                    #Replace low
                    low = prices[i]
                else:
                    best = max(prices[i]-low,best)
                

            return best

        

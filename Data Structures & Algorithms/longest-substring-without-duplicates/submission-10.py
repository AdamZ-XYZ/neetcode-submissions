class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        seen = set()
        size = 0
        biggest = size
        i = 0

        for j,c in enumerate(s):
          
            if c not in seen:
                seen.add(c)
            else:
                #how many to remove?
                while s[i] != c:
                    seen.remove(s[i])
                    i += 1
                i += 1
            biggest = max(j-i+1,biggest)
        
    
        return biggest
    
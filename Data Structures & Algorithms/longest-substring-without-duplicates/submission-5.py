class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        seen = {}
        size = 0
        biggest = size
        i = 0

        for c in s:
          
            if c not in seen:
                seen[c] = 1
                size += 1
            else:
                #duplicate
               
                biggest = max(size,biggest)
                seen[c] = 1

                #how many to remove?
                while s[i] != c:
                    size -= 1
                    seen.pop(s[i])
                    i += 1
                i += 1
        
            

        biggest = max(size,biggest)
        return biggest
    
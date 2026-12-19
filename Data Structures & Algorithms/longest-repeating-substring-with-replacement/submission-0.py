class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        i = 0
        best = 0
        highest_freq = 0
        counts = {}

        for j, c in enumerate(s):
            counts[c] = counts.get(c,0) +1
            window_length = j-i+1
            highest_freq = max(counts.values())
        
            #valid check
            if window_length - highest_freq <= k:
                best = max(best,window_length)
            else:
                while not window_length - highest_freq <= k:
                    counts[s[i]] -= 1
                    i += 1
                    highest_freq = max(counts.values())
                    window_length = j-i+1
                best = max(best,window_length)      

        return best





      
            

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        i, best, highest_freq,counts= 0,0,0,{}

        for j, c in enumerate(s):
            counts[c] = counts.get(c,0) +1
            window_length = j-i+1
            highest_freq = max(counts.values())


            #valid check
            while window_length - highest_freq > k:
                print(i)
                counts[s[i]] -= 1
                i += 1
                highest_freq = max(counts.values())
                window_length = j-i+1
            best = max(best,window_length)      

        return best





      
            

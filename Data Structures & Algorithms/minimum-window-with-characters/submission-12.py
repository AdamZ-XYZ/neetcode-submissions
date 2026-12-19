class Solution:
    def minWindow(self, s: str, t: str) -> str:
        
        # Early Exit
        if len(s) < len(t):
            return ""

        smallest = len(s)+1
        window, needed = {},{}
        for c in t:
            needed[c] = needed.get(c,0)+1

    
        i = 0
        satisfied = 0
        required = len(needed)
  
        for j,c in enumerate(s):

            window[c] = window.get(c,0)+1
            if c in needed and window[c] == needed[c]:
                satisfied += 1
                
            while satisfied == required:
        
                #is_valid(needed,window):
                window_length = j-i+1
                if window_length == len(t):
                    return s[i:j+1]
                
                if window_length < smallest:
                    smallest=window_length
                    best_i = i
                    best_j = j
                window[s[i]] -= 1
                if s[i] in needed and window[s[i]] < needed[s[i]]:
                    satisfied -= 1
                i += 1

                

         
        if smallest == len(s)+1:
            return ""
        else:     
            return s[best_i:best_j+1]
                

            

            
            
            


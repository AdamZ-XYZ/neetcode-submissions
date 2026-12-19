class Solution:
    def minWindow(self, s: str, t: str) -> str:
        
        # Early Exit
        if len(s) < len(t):
            return ""

        #Character needed as a freq dict
        smallest = float('inf')
        window = {}
        needed = {}
        for c in t:
            needed[c] = needed.get(c,0)+1

        def is_valid(needed, window):
            for c in needed:
                if window.get(c,0) < needed[c]:
                    return False
            return True


        i = 0
        best_i = 0
        best_j = 0 
        
        for j,c in enumerate(s):

            window[c] = window.get(c,0)+1
            
            while is_valid(needed,window):
                window_length = j-i+1
                
                if window_length < smallest:
                    smallest=window_length
                    best_i = i
                    best_j = j
                window[s[i]] -= 1
                i += 1
         
        if smallest == float('inf'):
            return ""
        else:     
            return s[best_i:best_j+1]
                

            

            
            
            


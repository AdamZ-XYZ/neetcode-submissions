class Solution:
    def isValid(self, s: str) -> bool:
        
        stack = list()

        if len(s) % 2 != 0:
            return False
        
        for bracket in s:
            match bracket:
                case '[':
                    stack.append(']')
                    continue
                case '{':
                    stack.append('}')
                    continue
                case '(':
                    stack.append(')')
                    continue
            
            if not stack:
                return False

            if bracket != stack[-1]:
                return False
            stack.pop()
        
    
        #Stack has to be empty                        
        return not stack
                
            
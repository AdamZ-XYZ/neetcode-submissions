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
                case ']':
                    if not stack:
                        return False
                    if stack[-1] != ']':
                        return False
                    stack.pop()
                case '}':
                    if not stack:
                        return False
                    if stack[-1] != '}':
                        return False
                    stack.pop()
                case ')':
                    if not stack:
                        return False
                    if stack[-1] != ')':
                        return False
                    stack.pop()
        
        print(stack)
        #Stack has to be empty                        
        if stack:
            return False
        return True
                
            
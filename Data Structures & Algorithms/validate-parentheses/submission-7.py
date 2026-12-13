class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for c in s:
            if c in '({[':
                stack.append(c)
            elif c in '}])':
                if len(stack) == 0:
                    return False
                elif c == ')':
                    if stack.pop() != '(':
                        return False
                elif c == '}':
                    if stack.pop() != '{':
                        return False
                elif c == ']':
                    if stack.pop() != '[':
                        return False
        return len(stack) == 0
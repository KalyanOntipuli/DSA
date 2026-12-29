class Solution:
    def isValid(self, s: str) -> bool:
        open_braces = ['(','{','[']
        closed_braces = [')','}',']']
        stack = []
        for x in s:
            if stack == [] and x in closed_braces:
                return False
            if x in open_braces:
                stack.append(x)
            elif stack != []:
                if x == ')' and stack[-1] != '(':
                    return False
                elif x == '}' and stack[-1] != '{':
                    return False
                elif x == ']' and stack[-1] != '[':
                    return False
                else:
                     stack.pop()
        if stack == []:
            return True
        return False
        
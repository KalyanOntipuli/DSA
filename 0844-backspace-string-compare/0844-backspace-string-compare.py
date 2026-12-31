class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        stack1 = []
        stack2 = []
        for x in s:
            if stack1 and x == '#':
                stack1.pop()
            elif x!='#':
                stack1.append(x)
        for x in t:
            if  stack2 and x == '#':
                stack2.pop()
            elif x!='#':
                stack2.append(x)
        print(stack1,stack2)
        return True if stack1 == stack2 else False
        
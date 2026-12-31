class Solution:
    def makeGood(self, s: str) -> str:
        i=0
        stack = []
        for x in s:
            if stack and (stack[-1].swapcase() == x):
                stack.pop()
            else:
                stack.append(x)
        return "".join(stack)
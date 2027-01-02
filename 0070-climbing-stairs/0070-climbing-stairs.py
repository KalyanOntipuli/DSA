class Solution:
    def climbStairs(self, n: int) -> int:
        l = [0,1,2]
        if n<3:
            return n
        for i in range(3,n+1):
            l.append(l[i-1]+l[i-2])
        return l[n]
        
class Solution:
    def longestPalindrome(self, s: str) -> str:
        output = ""
        length = len(s)
        for size in range(length,0,-1):
            for i in range(0,length-size+1):
                temp = s[i:i+size]
                if temp == temp[::-1]:
                    return temp
        

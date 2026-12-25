class Solution:
    @staticmethod
    def is_palindrome(s,i,j):
            while(i<j):
                if s[i]!=s[j]:
                    return False
                i+=1
                j-=1
            return True
    def validPalindrome(self, s: str) -> bool:
        if Solution.is_palindrome(s,0,len(s)-1):
            return True
        l=0
        r=len(s)-1
        while(l<r):
            if s[l] == s[r]:
                l+=1
                r-=1
            elif s[l] != s[r]:
                if Solution.is_palindrome(s,l+1,r):
                    return True
                elif Solution.is_palindrome(s,l,r-1):
                    return True
                return False
                
        
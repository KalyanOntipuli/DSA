class Solution:
    def isPalindrome(self, s: str) -> bool:
        l = []
        for x in s:
            if x.isalnum():
                l.append(x.lower())
        if l == l[::-1]:
            return True
        return False
        
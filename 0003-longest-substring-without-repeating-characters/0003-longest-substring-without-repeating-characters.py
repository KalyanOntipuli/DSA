class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        output=0
        length = len(s)
        for i in range(0,length):
            st = set()
            for j in range(i,length):
                ch = s[j]
                if ch in st:
                    break
                st.add(ch)
                output = max(output,len(st))
        return output
        
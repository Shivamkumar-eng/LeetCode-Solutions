class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        i=len(s)-1
        count=0
        while i>=0 and s[i]==" ":
            i-=1
        while i>=0:
            if s[i]==" ":
                return count
            count+=1
            i-=1
        return count
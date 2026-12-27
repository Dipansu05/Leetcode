class Solution:
    def appealSum(self, s: str) -> int:
        n=len(s)
        last = [-1]*26
        result=0
        for i in range(0,n):
            ch=ord(s[i])-ord('a')
            leftStart=i-last[ch]
            rightEnd=n-i
            result += leftStart*rightEnd
            last[ch]=i

        return result
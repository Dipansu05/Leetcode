class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = [0]*26
        for c in s:
            freq[ord(c)-ord('a')] += 1
        counts=[f for f in freq if f>0]
        counts.sort()
        d=len(counts)-k
        if d<=0:
            return 0
        ans=0
        for i in range(d):
            ans += counts[i]
        return ans
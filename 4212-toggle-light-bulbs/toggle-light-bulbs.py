class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        cnt=[0]*101
        for x in bulbs:
            cnt[x] += 1
        ans = []
        for i in range(1, 101):
            if cnt[i] % 2 != 0:
                ans.append(i)

        return ans
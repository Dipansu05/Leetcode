class Solution:
    def flipLights(self, n: int, press: int) -> int:
        n=min(n,3)
        if press==0:
            return 1
        if press==1:
            arr = [2,3,4]
            return arr[n-1]
        if press==2:
            arr = [2,4,7]
            return arr[n-1]

        arr=[2,4,8]
        return arr[n-1]
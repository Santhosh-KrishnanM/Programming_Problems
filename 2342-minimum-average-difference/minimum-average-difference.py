class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        d = {}
        n = len(nums)
        s = 0
        ps = 0
        ss = sum(nums)
        for i in range(0, n):
            ps += nums[i]
            ss -= nums[i]
            prefix = ps // (i+1)
            suffix = 0 if i == n - 1 else ss // (n-i-1)
            s = abs(prefix - suffix)
            d[i] = s
        return min(d, key = d.get)

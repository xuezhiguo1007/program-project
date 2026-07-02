"""汇总区间"""
from typing import List


class Solution:
    def summaryRanges(self, nums: List[int]) -> List[str]:
        res = []
        n = len(nums)
        if n == 0:
            return res
        start = nums[0]
        for i in range(n-1):
            if nums[i+1] != nums[i] + 1:
                if start == nums[i]:
                    res.append(f"{start}")
                else:
                    res.append(f"{start}->{nums[i]}")
                start = nums[i + 1]
        if start == nums[-1]:
            res.append(f"{start}")
        else:
            res.append(f"{start}->{nums[-1]}")
        return res

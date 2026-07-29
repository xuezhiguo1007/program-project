from typing import List


class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        """最大子数组和"""

        # 初始化一个dp数组，默认长度为0
        # 动态规划 和 卡登算法
        cur_max = nums[0]
        global_max = nums[0]
        for num in nums[1:]:
            cur_max = max(num, cur_max + num)
            if cur_max > global_max:
                global_max = cur_max
        return global_max

    def maxSubArray2(self, nums: List[int]) -> int:
        # 最大,kada算法
        n = len(nums)
        dp = [0] * n
        dp[0] = nums[0]
        for i in range(1, n):
            dp[i] = max(nums[i], dp[i-1] + nums[i])
        return max(dp)
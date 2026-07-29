from typing import List


class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        """带环最大子数组和"""

        def maxSubArray(nums: List[int]) -> int:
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

        def minSubArray(nums: List[int]) -> int:
            """最小数组和"""
            cur_min = nums[0]
            global_min = nums[0]
            for num in nums[1:]:
                cur_min = min(num, num + cur_min)
                if cur_min < global_min:
                    global_min = cur_min
            return global_min

        total = sum(nums)
        max_sum = maxSubArray(nums)
        min_sum = minSubArray(nums)
        if total == min_sum:
            return max_sum
        return max(max_sum, total - min_sum)
from typing import List


class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        """搜索插入位置"""
        left, right = 0, len(nums) - 1
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] < target:
                left = mid + 1
            else:
                right = mid
        return left

if __name__ == '__main__':
    print(Solution().searchInsert([1, 3, 5, 7], 3))
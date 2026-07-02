from typing import List
"""存在重复元素"""

class Solution:
    def containsNearbyDup(self, nums: List[int], k: int) -> bool:
        len = nums.__len__()
        for i in range(len):
            for j in range(i + 1, len):
                if nums[i] == nums[j] and abs(i - j) <= k:
                    return True
        return False

if __name__ == '__main__':
    print(Solution().containsNearbyDup(nums=[1, 1, 1, 4, 5], k=1))
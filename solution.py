from typing import List


class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        len = m + n - 1
        p1 = m - 1
        p2 = n - 1
        while p1 >= 0 and p2 >= 0:
            if nums1[p1] >= nums2[p2]:
                nums1[len] = nums1[p1]
                p1 = p1 - 1
            else:
                nums1[len] = nums2[p2]
                p2 = p2 - 1
            len -= 1
        if p2 > 0:
            while p2 > 0:
                nums1[len] = nums2[p2]
                len -= 1
                p2 -= 1


nums1 = [1, 2, 3, 0, 0, 0]
nums2 = [2, 5, 6]
if __name__ == "__main__":
    s = Solution()
    print(s.merge(nums1, 3, nums2, len(nums2)))

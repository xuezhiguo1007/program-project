import heapq
from typing import List


class Solution:
    def kSmallestPairs(self, nums1: List[int], nums2: List[int], k: int) -> List[List[int]]:
        m = len(nums1)
        n = len(nums2)
        res = []
        if m == 0 or n == 0:
            return res
        heap = []
        visited = set()
        heapq.heappush(heap, (nums1[0] + nums2[0], 0, 0))
        visited.add((0, 0))
        while heap and len(res) < k:
            sum_val, i, j = heapq.heappop(heap)
            res.append([nums1[i], nums2[j]])

            if j + 1 < n and (i, j+1) not in visited:
                visited.add((i, j+1))
                heapq.heappush(heap, (nums1[i] + nums2[j+1], i, j+1))
            if i + 1 < m and (i+1, j) not in visited:
                heapq.heappush(heap, (nums1[i+1] + nums2[j], i+1, j))
        return res
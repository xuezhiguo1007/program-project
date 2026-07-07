from typing import List
"""用最小的数量的箭引爆器球"""

class Solution:
    def findMinArrowShots(self, points: List[List[int]]) -> int:
        if not points:
            return 0
        points.sort(key = lambda x:x[1])
        res = 1
        arrow_pos = points[0][1]
        for s, e in points[1:]:
            if s > arrow_pos:
                res += 1
                arrow_pos = e
        return res
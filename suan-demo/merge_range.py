from typing import List
"""合并相似区间"""

class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        if not intervals:
            return []
        intervals.sort(key=lambda x: x[0])
        res = [intervals[0]]
        for start,end in intervals[1:]:
            last_start, last_end = res[-1]
            if start <= last_end:
                res[-1] = [last_start, max(end, last_end)]
            else:
                res.append([start, end])
        return res
if __name__ == '__main__':
    print(Solution().merge([[1,3],[3,4],[5,6]]))
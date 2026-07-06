from typing import List
"""三角形最小路径和"""

class Solution:
    def minimumTotal(self, triangle: List[List[int]]) -> int:
        """开始，结束，步长"""
        for i in range(len(triangle)-2, -1, -1):
            for j in range(len(triangle[i])):
                triangle[i][j] += min(triangle[i+1][j], triangle[i+1][j+1])
        return triangle[0][0]

if __name__ == '__main__':
    triangle = [[2], [3,4], [6,5,7], [4,1,8,3]]
    print(Solution().minimumTotal(triangle))
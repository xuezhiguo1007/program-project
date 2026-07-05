from typing import List


class Solution:
    def maximalSqquare(self, matrix: List[List[int]]) -> int:
        if not matrix or not matrix[0]:
            return 0
        m = len(matrix)
        n = len(matrix[0])
        dp = [[0] * n for _ in range(m)]
        max_side = 0
        for i in range(m):
            for j in range(n):
                if matrix[i][j] == "1":
                    if i == 0 or j == 0:
                        dp[i][j] = 1
                    else:
                        dp[i][j] = min(dp[i - 1][j], dp[i][j - 1], dp[i - 1][j - 1]) + 1
                    if dp[i][j] > max_side:
                        max_side = dp[i][j]
        return max_side * max_side

    def test_maximalSqquare(self):
        # 测试用例1: 正常情况
        matrix1 = [
            ["1", "0", "1", "0", "0"],
            ["1", "0", "1", "1", "1"],
            ["1", "1", "1", "1", "1"],
            ["1", "0", "0", "1", "0"]
        ]
        assert self.maximalSqquare(matrix1) == 4, "测试用例1失败"

        # 测试用例2: 全为0
        matrix2 = [["0"]]
        assert self.maximalSqquare(matrix2) == 0, "测试用例2失败"

        # 测试用例3: 单个1
        matrix3 = [["1"]]
        assert self.maximalSqquare(matrix3) == 1, "测试用例3失败"

        # 测试用例4: 全为1的2x2矩阵
        matrix4 = [
            ["1", "1"],
            ["1", "1"]
        ]
        assert self.maximalSqquare(matrix4) == 4, "测试用例4失败"

        # 测试用例5: 空矩阵
        matrix5 = []
        assert self.maximalSqquare(matrix5) == 0, "测试用例5失败"

        print("所有测试用例通过!")


if __name__ == "__main__":
    solution = Solution()
    solution.test_maximalSqquare()


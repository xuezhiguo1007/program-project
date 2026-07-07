class Solution:
    def hammingWeight(self, n: int) -> int:
        """位1的个数"""
        cnt = 0
        while n:
            cnt += n & 1
            n >>= 1
        return cnt

if __name__ == '__main__':
    print(Solution().hammingWeight(11))
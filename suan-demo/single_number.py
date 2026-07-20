from typing import List


class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        """异或"""
        res = 0
        for num in nums:
            res ^= num
        return res

    def singleNumber2(nums: List[int]) -> int:
        res = 0
        # 遍历32个二进制位
        for bit in range(32):
            mask = 1 << bit
            cnt = 0
            for num in nums:
                if num & mask:
                    cnt += 1
            if cnt % 3 == 1:
                res |= mask
        # 处理负数（Python int无限长，需要截断32位有符号整数）
        if res >= (1 << 31):
            res -= (1 << 32)
        return res

if __name__ == '__main__':
    s = Solution()
    print(s.singleNumber2([0,1,0,1,0,1,99]))
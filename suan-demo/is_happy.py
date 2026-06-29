"""快乐数"""
class Solution:
    def isHappy(self, n: int) -> bool:
        def get_sum(x):
            s = 0
            while x:
                d = x % 10
                s += d * d
                x //= 10
            return s
        slow = n
        fast = get_sum(n)
        while fast != 1 and fast != slow:
            slow = get_sum(slow)
            fast = get_sum(get_sum(fast))
        return fast == 1
if __name__ == '__main__':
    print(Solution().isHappy(19))
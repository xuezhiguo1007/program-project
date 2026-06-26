"""最小覆盖子串-滑动窗口"""
from collections import defaultdict
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        """最小覆盖子串"""
        """adeerddfdf   abc    """
        need = defaultdict(int)
        window = defaultdict(int)
        for c in t:
            need[c] += 1
        needCnt = len(need)
        left = 0
        min_len = float('inf')
        res_l = 0
        res_r = 0
        for right in range(len(s)):
            c = s[right]
            window[c] += 1
            if window[c] == need[c]:
                needCnt -= 1
            while needCnt == 0:
                cur_len = right - left + 1
                if cur_len < min_len:
                    min_len = cur_len
                    res_l = left
                    res_r = right
                left_c = s[left]
                if window[left_c] == need[left_c]:
                    needCnt += 1
                window[left_c] -= 1
                left += 1
        return s[res_l:res_r+1] if min_len != float('inf') else ""

if __name__ == '__main__':
    s = "ADOBECODEBANC"
    t = "ABC"
    print(Solution().minWindow(s, t))
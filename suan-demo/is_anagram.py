"""有效的字母异位词,换句话说就是"""
from collections import defaultdict


class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_len = len(s)
        t_len = len(t)
        if s_len != t_len:
            return False
        t_arr = [False] * t_len
        for i in range(s_len):
            judge_contain = False
            for j in range(t_len):
                if s[i] == t[j]:
                    if t_arr[j]:
                        continue
                    else:
                        judge_contain = True
                        t_arr[j] = True
                        break
            if not judge_contain:
                return False
        return True

    def isAnagrams(self, s: str, t: str) -> bool:
        return sorted(s) == sorted(t)

    def isAnagrams2(self, s: str, t: str) -> bool:
        s_len = len(s)
        t_len = len(t)
        if s_len != t_len:
            return False
        cnt = defaultdict(int)
        for c in s:
            cnt[c] += 1
        for c in t:
            cnt[c] -= 1
            if cnt[c] < 0:
                return False
        return all(v == 0 for v in cnt.values())

if __name__ == '__main__':
    print(Solution().isAnagrams("abbad", "abba"))
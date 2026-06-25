from typing import List, Counter

"""串联所有单词的子串"""
"""滑动窗口，判断出当前string，连续判断出开始索引"""
class Solution:
    def findSubstring(self, s: str, words: List[str]) -> List[str]:
        if not s or not words:
            return []
        word_num = len(words)
        word_len = len(words[0])
        total_len = word_len * word_num
        n = len(s)
        res = []
        word_cnt = Counter(words)
        for start_offset in range(word_len):
            left = start_offset
            window_cnt = Counter()
            match= 0
            for right in range(start_offset, n - word_len + 1, word_len):
                cur_word = s[right:right+word_len]
                if cur_word not in word_cnt:
                    window_cnt.clear()
                    left = right + word_len
                    continue
                window_cnt[cur_word] += 1
                if window_cnt[cur_word] == word_cnt[cur_word]:
                    match += 1
                while window_cnt[cur_word] > word_cnt[cur_word]:
                    left_word = s[left:left+word_len]
                    if window_cnt[left_word] == word_cnt[left_word]:
                        match -= 1
                    window_cnt[left_word] -= 1
                    left += word_len
                if match == len(word_cnt):
                    res.append(left)
        return res

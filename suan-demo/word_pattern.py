class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        """单词规律"""
        words = s.split()
        if len(pattern) != len(words):
            return False

        p2w = dict()
        w2p = dict()

        for c, word in zip(pattern, words):
            if c in p2w:
                if p2w[c] != word:
                    return False
            else:
                if word in w2p:
                    return False
                p2w[c] = word
                w2p[word] = c
        return True
if __name__ == '__main__':
    print(Solution().wordPattern("abba", "dog cat cat dog"))
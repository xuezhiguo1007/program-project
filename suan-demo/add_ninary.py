class Solution:
    def addBinary(self, a: str, b: str) -> str:
        """二进制求和"""
        i = len(a) - 1
        j = len(b) - 1
        carry = 0
        res = []
        while i >= 0 or j >= 0 or carry > 0:
            num_a = int(a[i]) if i >= 0 else 0
            num_b = int(b[j]) if j >= 0 else 0
            s = num_a + num_b + carry
            res.append(str(s%2))
            carry = s // 2
            i -= 1
            j -= 1
        return ''.join(reversed(res))
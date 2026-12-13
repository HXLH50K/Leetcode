class Solution:
    def shift(self, c: str, x: int) -> str:
        return chr(ord(c) + x)
    def replaceDigits(self, s: str) -> str:
        res = []
        for i, ch in enumerate(s):
            if ch.isdigit():
                res.append(self.shift(s[i-1], int(ch)))
            else:
                res.append(ch)
        return ''.join(res)
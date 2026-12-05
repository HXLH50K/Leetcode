class Solution:
    def resultingString(self, s: str) -> str:
        i = 0
        while True:
            if i >= len(s) - 1:
                break
            if abs(ord(s[i]) - ord(s[i + 1])) == 1 or s[i] == 'a' and s[i + 1] == 'z' or s[i] == 'z' and s[i + 1] == 'a':
                s = s[:i] + s[i + 2:]
                i = max(i - 1, 0)
            else:
                i += 1
        return s
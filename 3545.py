from collections import Counter
class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = Counter(s)
        n = len(s)
        cnt = 0
        for i, num in enumerate(sorted(freq.values(), reverse=True)):
            if i == k:
                break
            cnt += num
        return n - cnt
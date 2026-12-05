class Solution:
    def canAliceWin(self, n: int) -> bool:
        if n < 10:
            return False
        if 10 <= n < 19: #+9
            return True
        if 19 <= n < 27: #+8
            return False
        if 27 <= n < 34: #+7
            return True
        if 34 <= n < 40: #+6
            return False
        if 40 <= n < 45: #+5
            return True
        if 45 <= n < 49: #+4
            return False
        if 49 <= n < 52: #+3
            return True
        if 52 <= n < 54: #+2
            return False
        if 54 <= n < 55: #+1
            return True
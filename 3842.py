from collections import Counter


class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        count = Counter(bulbs)
        result = []
        for bulb in bulbs:
            if count[bulb] % 2 == 1:
                result.append(bulb)
        return sorted(list(set(result)))

class Solution:
    def kthDistinct(self, arr: List[str], k: int) -> str:
        solo = dict()
        for i, s in enumerate(arr):
            if s in solo:
                solo[s] = -1
            else:
                solo[s] = i
        solo = [(s, i) for s, i in solo.items() if i != -1]
        solo.sort(key=lambda x: x[1])
        return solo[k - 1][0] if k <= len(solo) else ""

class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        lighted = [False] * n
        for i in range(n):
            if lights[i] == 0:
                continue
            for j in range(max(0, i - lights[i]), min(n, i + lights[i] + 1)):
                lighted[j] = True

        dark_groups = []
        i = j = 0
        while i < n:
            if not lighted[i]:
                j = i
                while j < n and not lighted[j]:
                    j += 1
                dark_groups.append((i, j - 1))
                i = j
            else:
                i += 1

        res = 0
        for start, end in dark_groups:
            length = end - start + 1
            res += (length + 2) // 3
        return res

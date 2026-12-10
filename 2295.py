class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        index_map = {num: i for i, num in enumerate(nums)}
        for old_val, new_val in operations:
            idx = index_map[old_val]
            nums[idx] = new_val
            index_map[new_val] = idx
        return nums
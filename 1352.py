class ProductOfNumbers:

    def __init__(self):
        self.nums = []
        

    def add(self, num: int) -> None:
        self.nums.append(num)

    def getProduct(self, k: int) -> int:
        if k > len(self.nums):
            return 0
        product = 1
        for i in range(len(self.nums) - k, len(self.nums)):
            product *= self.nums[i]
        return product


# Your ProductOfNumbers object will be instantiated and called as such:
# obj = ProductOfNumbers()
# obj.add(num)
# param_2 = obj.getProduct(k)
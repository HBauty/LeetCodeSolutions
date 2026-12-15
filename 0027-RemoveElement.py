class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        k = 0
        for e in nums:
            if e != val:
                nums[k] = e
                k += 1
        return k

class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        #remove any val in nums and return updated nums
        k = 0
        for num in nums:
            if num != val:
                nums[k] = num #reassign value in following order
                k += 1
        return k
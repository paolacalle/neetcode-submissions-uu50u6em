class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        N = len(nums)
        i, j = 0, N - 1

        if N == 0:
            return 0

        s = 0
        while i <= j:
            
            if nums[i] == val:
                nums[i], nums[j] = nums[j], nums[i]
                j -= 1
            else:
                i += 1

        return i

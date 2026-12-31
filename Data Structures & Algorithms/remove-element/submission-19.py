class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        N = len(nums)
        i, j = 0, N - 1

        if N == 0 or (i == j and nums[i] == val):
            return 0

        s = 0
        while i < j:
            
            # is i valid 
            if nums[i] != val:
                i += 1
            else:
                while i < j and nums[j] == val:
                    s += 1
                    j -= 1

                s += 1
                nums[i], nums[j] = nums[j], nums[i]
                j -= 1
                i += 1

        if nums[j] == val:
            s += 1

        print(nums, i, j, s)


        return max(0, N - s)

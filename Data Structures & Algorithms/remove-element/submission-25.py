class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        
        swap_index = 0 

        for n in nums:
            if n != val:
                nums[swap_index] = n
                swap_index += 1

        return swap_index

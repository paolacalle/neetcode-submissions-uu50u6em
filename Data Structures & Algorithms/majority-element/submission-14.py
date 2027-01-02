class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        nums.sort() 
        N = len(nums)

        boundary = N / 2

        return nums[int(boundary)]



        
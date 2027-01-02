class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        nums.sort() 
        N = len(nums)
        c = [nums[0],1] # number and count 

        boundary = N / 2

        for i in range(1, N):
            if c[0] == nums[i]:
                c[1] += 1
            else:
                print(c, boundary)
                if c[1] > boundary:
                    return c[0]

                c[0] = nums[i]
                c[1] += 1


        return c[0]

        
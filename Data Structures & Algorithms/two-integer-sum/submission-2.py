from collections import defaultdict

class Solution:
    def twoSum(self, nums: List[int], t: int) -> List[int]:
        mem = {}

        for i, n in enumerate(nums):
            diff = t - n 

            if diff in mem and mem[diff] != i:
                return [mem[diff], i]

            mem[n] = i


        





        

        



        
        
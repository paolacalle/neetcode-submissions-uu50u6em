class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        occ = {}
        
        for n in nums:
            occ[n] = 1 + occ.get(n, 0)

        freq = [[] for i in range(len(nums) + 1)]
        for key, count in occ.items():
            freq[count].append(key)

        res = []
        
        # print(freq)
        for i in range(len(freq) - 1, -1, -1):
            
            if k != 0 and freq[i]:
                for n in freq[i]:
                    res.append(n)
                    k -= 1 

                    if k == 0:
                        return res

        return res


        
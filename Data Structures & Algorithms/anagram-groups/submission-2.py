class Solution:


    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        def getKey(s):
            key = [0] * 26 

            for c in s:
                index = abs(ord(c) - ord('a'))
                key[index] += 1 

            return f"{key}"

        mem = {}

        for s in strs:
            k = getKey(s)

            if k not in mem:
                mem[k] = [s]
            else:
                mem[k].append(s)

        return list(mem.values())
        
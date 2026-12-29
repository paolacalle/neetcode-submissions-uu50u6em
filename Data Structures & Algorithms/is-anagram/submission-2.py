class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        mem = {}

        for i in s:
            
            if i not in mem:
                mem[i] = 1
            else:
                mem[i] += 1

        for i in t:
            if i not in mem:
                return False 

            mem[i] -= 1

            if mem[i] < 0:
                return False 

        for v in mem.values():
            if v != 0:
                return False 

        return True 

                
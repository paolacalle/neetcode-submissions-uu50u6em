class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        
        # find smallest work 
        s_word = None
        for s in strs:
            if not s_word or len(s) < len(s_word):
                s_word = s
        
        print(s_word)

        # compare
        res = ""
        for i, c in enumerate(s_word):
            for s in strs:
                if i > len(s) - 1 or c != s[i]:
                    return res

            res += c

        return res


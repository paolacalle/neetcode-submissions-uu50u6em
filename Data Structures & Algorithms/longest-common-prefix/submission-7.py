class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        
        # find smallest word
        s_word = None
        for s in strs:
            if not s_word or len(s) < len(s_word):
                s_word = s
        
        # compare
        e = 0
        for i, c in enumerate(s_word):
            print(e)
            for s in strs:
                if i > len(s) - 1 or c != s[i]:
                    return s_word[:e]

            e = i + 1

        return s_word[:e]


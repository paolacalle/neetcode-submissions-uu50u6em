class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:

        index = 0
        N = len(strs)
        
        len_of_smallest_word,smallest_word = len(strs[0]), strs[0]

        for word in strs:
            if len(word) < len_of_smallest_word:
                len_of_smallest_word = len(word)
                smallest_word = word
        


        for i in range(len_of_smallest_word):

            char = smallest_word[i]

            for j in range(N):

                if char != strs[j][i]:
                    return smallest_word[:i] 


        return smallest_word
        
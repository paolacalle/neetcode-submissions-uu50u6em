class Solution:


    def isPalindrome(self, s: str) -> bool:
        i, j = 0, len(s) - 1

        def verify(index):
            if ord('a') <= ord(s[index].lower()) <= ord('z'):
                return True
    
            try:
                int(s[index])
                return True
            except:
               return False


        while i < j:
            while i < j and not verify(i):
                i += 1

            while i < j and not verify(j):
                j -= 1

            if s[i].lower() != s[j].lower():
                return False 

            i += 1
            j -= 1

        return True

            





                

        
class Solution:
    def isPalindrome(self, s: str) -> bool:
        #given a string, true t/f if is a palindrome.
        #questions: do we get rid of white spaces, how do we handle case-sensitivity?
        #ex: "racecar" = true, "ar" = false, "raar" = true

        l, r = 0, len(s) - 1
        while l < r:
            while l < r and not s[l].isalnum(): #left char is whitespace 
                l+=1
            while l < r and not s[r].isalnum():
                r-=1
            #char comparison (if don't match we can return false)
            if s[l].lower() != s[r].lower():
                return False
            #valid comparison
            l+=1
            r-=1
        return True
        
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        #given string s, find length longest substring (no dupe chars)
        #shrink our window when we find a dupe
        #questions: empty string?: no, case-sensitive?, does space count as ASCII?: yes.
        #ex: "zxyz" = 3, "zz" = 1

        seen = set()
        #I want our window to grow until we find a dupe, then shrink from the left until the dupe is gone, then continue
        #as we go continue to update our maximum length
        l = 0
        maxLength = 0
        for r in range(len(s)):
            #case we find a dupe
            while s[r] in seen: #xzyz
                seen.remove(s[l])
                l+=1
            #update our max length val each iteration
            seen.add(s[r]) #adding the right char to our set
            maxLength = max(maxLength, (r - l + 1)) #what is our computation to find the length? r - l + 1
        return maxLength
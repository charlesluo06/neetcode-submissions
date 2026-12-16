class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        #given 2 strings
        #return: true if both are anagrams of each other, else false
        #anagrams: contain the same chars, counts of each chars are the same

        #questions: can't be empty, can be large length, only lowercase

        #ex: "racecar", "carrace" = true | "car", "lab" = false | "rr", "rr" = true

        s1 = {} #initialize hash map (seen[n] = count)
        s2 = {} #second hash map

        for x in s:
            s1[x] = s1.get(x, 0) + 1
        
        for x in t:
            s2[x] = s2.get(x, 0) + 1

        if s1 == s2:
            return True
        else:
            return False

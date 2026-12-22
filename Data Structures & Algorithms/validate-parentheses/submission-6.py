class Solution:
    def isValid(self, s: str) -> bool:
        #given string s, only brackets
        #every open bracket must have closing bracket in the same order
        #most recent open must have the most recent close
        #no empty, but can only have one char
        #stack
        #pairings: detect if closing matches with open (key/hash)


        #ex: [] = true, [({})] = true
        seen = [] #only append open brackets
        pairings = {"]": "[", "}": "{", ")": "("} #pairings[n] = seen[-1], if closing matches top of stacks opening pair
        for x in s:
            if x in "({[": #appending open brackets in order
                seen.append(x)
            else: #closing bracket case
                if not seen or pairings[x] != seen[-1]: #if closing doesn't match our pairing, return False
                    return False
                seen.pop()
        return not seen
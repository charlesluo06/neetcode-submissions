class Solution:
    def isValid(self, s: str) -> bool:
        #given a string s, of chars "(){}[]"
        #valid if every open bracket has/is closed in the correct order
        #can have one bracket at min in the array
        #ex: [] = true, [{}] = true (correct order)
        #signals: stack, dict that pairs closing to their opening

        seen = [] #init stack
        pairs = {")": "(", "}": "{", "]": "["}
        #iterate thru string
        for x in s:
            #closing bracket case
            if x in pairs:
                if not seen or pairs[x] != seen[-1]: #closing bracket does not match the opening bracket or the stack is empty
                    return False
                else:
                    seen.pop() #matching pair
            #opening bracket case
            else:
                seen.append(x)
        return not seen #return true if stack is empty

class Solution:
    def isValid(self, s: str) -> bool:
        #given: string s, contains chars like (), {}, []
        #True/False if every open has a close, closed in correct order
        #questions: at least 2 chars, what if it starts with a closing bracket
        #ex: "[]" = true, "[{[]}]" = true, "[{]}" = false


        #most recent opening bracket has to be most recent closing bracket (order: recent to least recent in closing)
        #tracking most recent to least recent (stack)

        pairs = {')': '(', '}': '{', ']': '['} #matching pairs to each to know what to check for
        stack = []
        for x in s:
            #case for closing
            if x in pairs:  #does it match with most recent opening
                if not stack or stack.pop() != pairs[x]: # ):(
                    return False
            #case for opening
            else:
                stack.append(x)
        return not stack
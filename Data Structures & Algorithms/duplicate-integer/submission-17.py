class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        #given: array
        #return: true if yes, false if no.
        #ex: [1, 2, 3] = false, [1, 1] = true, [] = false. Can be large so want to keep fast

        seen = set() #intializing our set

        nums.sort()
        for x in nums:
            if x in seen:
                return True
            seen.add(x)
        return False
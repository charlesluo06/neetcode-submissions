class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        #given an array of ints, target (int)
        #return the indices of the elements that add up to target
        #questions: can it be empty? : no, always a valid solution? : yes, 

        #ex: [5,6,10] target = 11, return [0,1]


        seen = {} #seen[n] = i

        for i, n in enumerate(nums):
            diff = target - n # 11 - 6 = 5
            if diff in seen: #found a solution
                return [seen[diff], i]
            seen[n] = i
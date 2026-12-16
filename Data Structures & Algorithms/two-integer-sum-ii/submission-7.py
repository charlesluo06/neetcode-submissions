class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        #given an array of ints, sorted, return the 2 indices whos vals sum is target
        #questions: is there always one valid solution?
        #signal: sorted already that moves thru with 2 numbers
        #ex: [1, 1] target: 2 ([1, 2]), [1,2,4,5] target = 7 ([2, 4])
        #brute force method prob is to iterate thru nested loops and compute the sum for each combo.
        #since its sorted im able to use 2 ptrs that move inward according to the sum of the 2 ptrs
        l = 0
        r = len(numbers) - 1
        while l < r:
            sum = numbers[l] + numbers[r] #[1, 1]
            if sum == target:
                return [l + 1, r + 1] #1-indexed
            if sum < target:
                l+=1
            if sum > target:
                r-=1


        
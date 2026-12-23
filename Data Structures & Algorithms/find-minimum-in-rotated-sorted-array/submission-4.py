class Solution:
    def findMin(self, nums: List[int]) -> int:
        #given: array of length n, originally sorted inc order.
        #notes: rotated between 1 and n times, all ints are unique, nonempty array
        #return min element of the array
        #algo must be O(logn) time: binary search

        #since inc, everything to the left is smaller
        #ex: [3,4,5,6,1,2] = 1, [1,2,3,4,5] = 1, [1] = 1


        #res = 1
        #keep track of a min
        #left chunk = bigger, right chunk = smaller
        #i want our code to compare our middle to the right side, pick side depending on if right is smaller or bigger than mid
        
        #trace: nums=[3,4,5,6,1,2]
        l = 0
        r = len(nums) - 1
        res = nums[0]
        while l <= r:
            mid = (l + r) // 2
            res = min(res, nums[mid])
            #2 cases
            #1. r is bigger
            if nums[r] > nums[mid]:
                r = mid - 1
            #2. mid is bigger
            elif nums[r] < nums[mid]:
                l = mid + 1
            elif nums[r] == nums[l]:
                l += 1
        return res
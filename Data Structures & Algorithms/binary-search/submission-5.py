class Solution:
    def search(self, nums: List[int], target: int) -> int:
        #given array of distinct integers (sorted increasing), given int target
        #goal: search for target within array, if exists return index, else return -1
        #notes: can be empty, must run in O(logn) time.
        #signal: binary search O(logn) time.

        #ex: [-1, 0, 2, 4, 6 ,8] target = 4, res = 3

        l = 0
        r = len(nums) - 1
        while l <= r: #dont skip last val
            mid = (l + r) // 2 #mid val
            if nums[mid] == target:
                return mid #return index (found target)
            elif nums[mid] < target:
                l = mid + 1
            else:
                r = mid - 1
        return -1
class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        #given array of ints
        #return all triplets with distinct values that sum to 0
        #no dupe triplets, any order
        #questions: always a valid triplet?: no, can we use sort within the time constraint?: yes

        nums.sort() #sort the list
        #im thinking since we have 3 ints we need to check and only 2 ptrs,
        #we have the outer loop to do a one pass and nest the two ptr while loop to run and check for valid pairings as well.
        
        #ex:[-1,0,1,2,-1,-4] -> [-4,-1,-1,0,1,2]

        #need to store all triplets, handle dupe case
        triplets = []
        #init 2ptr approach for nested loop
        #outer loop:
        for i in range(len(nums)):
            l = i + 1
            r = len(nums) - 1
            while l < r: #sorted, shrink left if smaller, shrink right if bigger
                total = nums[i] + nums[l] + nums[r]
                currTriplets = [nums[i],nums[l],nums[r]]
                if total < 0:
                    l += 1
                elif total > 0:
                    r -= 1
                elif total == 0 and currTriplets not in triplets: #total == 0
                    triplets.append([nums[i],nums[l],nums[r]])
                    l += 1
                    while l < r and nums[l] == nums[l-1]:
                        l+=1  #dupe case
                else:
                    l+=1
        return triplets
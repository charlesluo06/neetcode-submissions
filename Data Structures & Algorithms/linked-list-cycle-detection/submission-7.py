# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        #given head of a list.
        #return true/false if cycle
        #can be empty

        #ex: [1,2,3,4] = index = 1
        #slow = 1, 2, 3 fast = 2, 4, 3. Cycle = true
        #normal list: 1,2,3,4

        slow = head
        fast = head
        while fast and fast.next:
            #iterate slow and fast
            slow = slow.next        #move once
            fast = fast.next.next   #move twice
            if fast == slow: #did a loop and cycle exists
                return True
        return False



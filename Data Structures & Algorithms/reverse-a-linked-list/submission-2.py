# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        #given a singly linked list, reverse the list
        #return the new beginning of the list (return curr?)
        #ex: [0, 1, 2, 3] = [3, 2 , 1, 0]

        curr = head
        prev = None
        while curr:
            currNext = curr.next #save our list
            curr.next = prev # rewire
            prev = curr #move both ptrs forward
            curr = currNext
        return prev

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        #given the heads of 2 sorted linked lists
        #merge them into 1 sorted linked list
        #return head of the new sorted linked list

        #signals: NEW list, so building a new list?
        #notes: lists can be empty, can be different lengths

        #ex: list1 = [1,2,4], list2 = [1,3,5] -> newList = [1,1,2,3,4,5]
        #ex: list1 = [1], list2 = [1,2] -> newList = [1,1,2]
        dummy = ListNode() #creating the new list
        tail = dummy


        while list1 and list2:
            #compare from both lists, whichever is less we add that one
            #if equal doesn't matter
            if list1.val <= list2.val:
                tail.next = list1 #pts to new node. [dummy, 1, ]
                tail = tail.next #update tail
                list1 = list1.next
            else:
                tail.next = list2
                tail = tail.next
                list2 = list2.next
        #case if a list still has nodes
        if list1:
            tail.next = list1
        else:
            tail.next = list2
        return dummy.next

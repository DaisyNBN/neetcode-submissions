# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = node = ListNode() #1 dummy node and 1 pointer

        while list1 and list2: #when them not empty
            if list1.val < list2.val: #check the val of curr node, now is first node aka head
                node.next = list1 #add next node is list 1 (first node is null)
                list1 = list1.next #move pointer to the next node in list 1, now is second node
            else:
                node.next = list2
                list2 = list2.next
            node = node.next #move pter to next node new linked list
        
        node.next = list1 or list2 #this one to add remaining node of still non empty list to merge list

        return dummy.next

        
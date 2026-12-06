# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None
        curr = head #=1
        #1->2->3
        # curr is 2, curr.prev is 1
        # curr is 3, curr.prev is 2



        while curr: #when curr is empty mean it already loop whole list
            temp = curr.next #let temp has value of next node temp = 2/ = 3 / =None
            curr.next = prev #let next node has value of prev (now is None) =None/ 1 / =2 ==> this important step to switch the arrow
            prev = curr #let prev has value of curr (from None to head) = 1 / = 2 / = 3
            curr = temp #and curr has value of temp which is next node = 2 / =3 / = None
        return prev
 

        
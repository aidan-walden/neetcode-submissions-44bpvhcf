# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def swap_node_order(self, n1: ListNode, n2: Optional[ListNode]) -> ListNode:
        if n2 is None:
            return n1
        new_head = self.swap_node_order(n2, n2.next)
        n2.next = n1
        n1.next = None
        return new_head

    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head is None or head.next is None:
            return head

        return self.swap_node_order(head, head.next)
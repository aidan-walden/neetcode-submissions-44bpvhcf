# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        pos = 0
        if not head:
            return False
        node = head
        seen = {}
        while node is not None:
            if node in seen:
                return True
            seen[node] = pos
            pos += 1
            node = node.next
        return False
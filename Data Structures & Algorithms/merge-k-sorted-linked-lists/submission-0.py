# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        result_head = None
        prev_node = None

        # next_elements stores the next element of each linked list
        # that must be appended to the answer.
        # next_elements[i] corresponds to the next element for the i-th list in `lists`
        next_elements = []

        # populate element list with first node of each list
        for head_node in lists:
            if head_node is None:
                continue
            next_elements.append(head_node)

        
        def find_smallest(nodes: List[Optional[ListNode]]) -> tuple[int, Optional[ListNode]]:
            smallest: Optional[ListNode] = None
            index = -1

            for i, node in enumerate(nodes):
                if node is None:
                    continue
                if smallest is None or node.val < smallest.val:
                    smallest = node
                    index = i

            return index, smallest

        while True:
            index, smallest = find_smallest(next_elements)
            if smallest is None:
                return result_head

            if prev_node is None:
                result_head = ListNode(smallest.val)
                prev_node = result_head
            else:
                prev_node.next = ListNode(smallest.val)
                prev_node = prev_node.next


            next_elements[index] = smallest.next

        
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        order = defaultdict(list)
        for l in lists:
            node = l
            while node:
                order[node.val].append(node)
                node = node.next

        ordered = dict(sorted(order.items()))

        newListNode = ListNode(0)
        dummy = newListNode

        for _, node_list in ordered.items():
            for node in node_list:
                dummy.next = node
                dummy = dummy.next

        return newListNode.next
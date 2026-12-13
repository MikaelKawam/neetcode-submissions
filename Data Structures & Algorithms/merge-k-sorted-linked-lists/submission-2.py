# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        nodes = []
        for l in lists:
            node = l
            while node:
                nodes.append(node.val)
                node = node.next

        nodes.sort()

        newListNode = ListNode(0)
        dummy = newListNode

        for val in nodes:
            dummy.next = ListNode(val)
            dummy = dummy.next

        return newListNode.next
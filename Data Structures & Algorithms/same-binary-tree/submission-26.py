# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:      
        q1 = [p]
        q2 = [q]

        while q1 and q2:
            node1 = q1.pop()
            node2 = q2.pop()

            if not node1 and not node2:
                continue
            if not node1 and node2:
                return False 
            if node1 and not node2:
                return False 
            if node1.val != node2.val:
                return False 

            q1.append(node1.left)
            q1.append(node1.right)

            q2.append(node2.left)
            q2.append(node2.right)

        return True
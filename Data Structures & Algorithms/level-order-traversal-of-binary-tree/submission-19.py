# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        q = [root]

        res = []
        while q:
            currlist = []
            currq = []
            for node in q:
                currlist.append(node.val)

                if node.left:
                    currq.append(node.left)

                if node.right:
                    currq.append(node.right)
                    
            q = currq         
            res.append(currlist)

        return res
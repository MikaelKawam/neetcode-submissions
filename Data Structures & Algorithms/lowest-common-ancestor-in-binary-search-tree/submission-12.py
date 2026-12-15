class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        curr = root

        while curr:
            # Both p and q are in the right subtree
            if p.val > curr.val and q.val > curr.val:
                curr = curr.right
            # Both p and q are in the left subtree
            elif p.val < curr.val and q.val < curr.val:
                curr = curr.left
            # Split point found (or curr equals p or q)
            else:
                return curr
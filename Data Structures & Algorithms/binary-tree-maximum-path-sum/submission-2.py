class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        
        resMaxSum = float("-inf")
        def dfs(node):
            nonlocal resMaxSum
            if not node:
                return 0
            
            left_gain = max(0, dfs(node.left))
            right_gain = max(0, dfs(node.right))

            resMaxSum = max(node.val + left_gain + right_gain, resMaxSum)
            return node.val + max(left_gain, right_gain)
        
        dfs(root)
        return resMaxSum
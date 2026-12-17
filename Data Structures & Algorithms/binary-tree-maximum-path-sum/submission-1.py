class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        
        resMaxSum = float("-inf")
        def dfs(node):
            nonlocal resMaxSum
            if not node:
                return 0
            
            left_gain = 0
            right_gain = 0

            if node.left:
                res = dfs(node.left)
                if res > 0:
                    left_gain += res
            if node.right:
                res = dfs(node.right)
                if res > 0:
                    right_gain += res

            resMaxSum = max(node.val + left_gain + right_gain, resMaxSum)
            return node.val + max(left_gain, right_gain)
        
        dfs(root)
        return resMaxSum
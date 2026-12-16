class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:

        count = 0
        def dfs(node, k):
            nonlocal count
            if node and node.left:
                res = dfs(node.left, k) 
                if res is not None:
                    return res
            
                
            count +=1
            if count == k:
                return node.val

            if node.right:
                return dfs(node.right, k) 
                          
        
        return dfs(root, k)
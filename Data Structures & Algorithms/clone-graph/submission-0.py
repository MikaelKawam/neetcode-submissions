class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        visited = {}
        def dfs(cur):
            if not cur:
                return None
            if cur.val in visited:
                return visited[cur.val]

            NewNode = Node(cur.val)
            visited[cur.val] = NewNode
            for i in range(len(cur.neighbors)):
                NewNode.neighbors.append(dfs(cur.neighbors[i]))

            return NewNode

        
        return dfs(node)
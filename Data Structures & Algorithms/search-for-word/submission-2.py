class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        rows, cols = len(board), len(board[0])
        visited = set()

        def dfs(r, c, i):
            # Found the whole word
            if i == len(word):
                return True

            # Out of bounds, wrong letter, or already visited
            if (
                r < 0 or c < 0 or r >= rows or c >= cols
                or board[r][c] != word[i]
                or (r, c) in visited                
            ):
                return False

            # Choose (mark visited)
            visited.add((r,c))

            # Explore all 4 directions
            res = (
                dfs(r + 1, c, i + 1) or
                dfs(r - 1, c, i + 1) or
                dfs(r, c + 1, i + 1) or
                dfs(r, c - 1, i + 1)
            )

            visited.remove((r,c))
            return res


        for r in range(rows):
            for c in range(cols):
                if dfs(r,c,0):
                    return True
                
        return False

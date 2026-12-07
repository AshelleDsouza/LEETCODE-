
class Solution:
    def solve(self, board: List[List[str]]) -> None:

        rows = len(board)
        cols = len(board[0])

        def dfs(r, c):

            if r < 0 or r >= rows or c < 0 or c >= cols:
                return

            if board[r][c] != 'O':
                return

            board[r][c] = '#'

            dfs(r + 1, c)
            dfs(r - 1, c)
            dfs(r, c + 1)
            dfs(r, c - 1)

        # Check first and last columns
        for r in range(rows):
            dfs(r, 0)
            dfs(r, cols - 1)

        # Check first and last rows
        for c in range(cols):
            dfs(0, c)
            dfs(rows - 1, c)

        # Convert remaining O to X and protected cells back to O
        for r in range(rows):
            for c in range(cols):

                if board[r][c] == 'O':
                    board[r][c] = 'X'

                elif board[r][c] == '#':
                    board[r][c] = 'O'

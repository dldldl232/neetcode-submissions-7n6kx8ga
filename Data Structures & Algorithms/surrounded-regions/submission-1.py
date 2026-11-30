class Solution:
    def solve(self, board: List[List[str]]) -> None:
        dirs = [(-1,0), (1,0), (0,-1), (0,1)]
        rows, cols = len(board), len(board[0])
        # rows[0] and rows[len(board) - 1] => even if o exist we leave it be
        # cols[0] and cols[len(board) - 1] => same
        # => so in a sense we would only look at that inner square region to see if it is O cells

        # the position of the inner squares would be rows[1] < rows[len(board) - 1]
        # and cols[1] < cols[len(board) - 1]
        # => within this range we check if a surronded region exist (check if cell is o)
        # => if region exist then we check if the connected cells mostly in the border are connected to O cells that are in the border
        def search(start):
            q = deque([start])
            r, c = q.popleft()
            if board[r][c] == "O":
                for dr, dc in dirs:
                    nr = r + dr
                    nc = c + dc

                    if 0 <= nr < rows and 0 <= nc < cols:
                        if (nr, nc) in oBorder:
                            break
                        board[r][c] = "X"
                                            

        oBorder = set()

        """We first loop through the borders"""
        # rows
        for c in range(cols):
            if board[0][c] == "O":
                oBorder.add((0, c))
            
            if board[rows-1][c] == "O":
                oBorder.add((rows-1, c))
        
        # cols
        for r in range(rows):
            if board[r][0] == "O":
                oBorder.add((r, 0))
            
            if board[r][cols-1] == "O":
                oBorder.add((r,cols-1))
        
        """Now we loop through the inner squares"""
        # we check if each cell is O 
        # if true we check if the connected cells are in oBorder
        # if true we stop, we do not consider this as a region
        # else we change O to X

        for r in range(1, rows-1):
            for c in range(1, rows-1):
                search((r,c))
     


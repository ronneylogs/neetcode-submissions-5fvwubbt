class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        # create return array
        res = []

        # create board, initializing each cell as .
        board = [["."] * n for i in range(n)]


        # create backtracking function
        def backtrack(r):

            # if we are at the end of the row,
            if n == r:
                # add the rows to the return array
                copy = ["".join(row) for row in board]
                res.append(copy)
                return
        

            # loop through every possible column
            for c in range(n):
                # check if we can place a queen at the current cell
                if self.isValid(r,c,board):
                    # place queen
                    board[r][c] = "Q"
                    # backtrack
                    backtrack(r+1)
                    # drop queen
                    board[r][c] = "."

        backtrack(0)

        return res

    def isValid(self,row,col,board):


        # check top
        r = row-1
        while r >=0:
            if board[r][col] == "Q":
                return False
            r -= 1

        # check top-left
        r = row-1
        c = col-1
        while r>=0 and c>=0:
            if board[r][c] == "Q":
                return False
            r -= 1
            c -= 1


        # check top-right
        r = row-1
        c = col+1
        while r>=0 and c<len(board[0]):
            if board[r][c] == "Q":
                return False
            r -= 1
            c += 1


        return True

        




# two parts
    # backtracking step

    # validation step
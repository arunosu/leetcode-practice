class Solution:

    def is_valid(self, board, r, c, val):

        if val in board[r]:
            return False

        for i in range(9):
            if board[i][c] == val:
                return False

        br = (r // 3) * 3
        bc = (c // 3) * 3

        for i in range(3):
            for j in range(3):
                if board[br + i][bc + j] == val:
                    return False

        return True


    def solve(self, board):

        for r in range(9):
            for c in range(9):

                if board[r][c] == 0:

                    for val in range(1, 10):

                        if self.is_valid(board, r, c, val):

                            board[r][c] = val

                            if self.solve(board):
                                return True

                            board[r][c] = 0

                    return False

        return True


    def getSum(self, a: int, b: int) -> int:

        rows = [
            "0,7,0,5,8,3,0,2,0",
            "0,5,9,2,0,0,3,0,0",
            "3,4,0,0,0,0,5,0,7",
            "7,9,5,0,0,0,6,3,2",
            "0,0,3,6,9,7,1,0,0",
            "6,8,0,0,0,2,7,0,0",
            "9,1,4,8,3,5,0,7,6",
            "0,3,0,7,0,1,4,9,5",
            "5,6,7,4,2,9,0,1,3"
        ]

        board = [list(map(int, row.split(","))) for row in rows]
        print("INPUT BOARD:")
        for row in board:
            print(row)

        if self.solve(board):
            print("PRINTING SOLUTION")
            for row in board:
                print(row)
        else:
            print("Sudoku has no valid solution")

        return 0

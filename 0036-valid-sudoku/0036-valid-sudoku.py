
class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        # Check rows
        for i in range(9):
            seen = [False] * 10

            for j in range(9):
                value = board[i][j]

                if value == ".":
                    continue

                num = int(value)

                if seen[num]:
                    return False

                seen[num] = True

        # Check columns
        for j in range(9):
            seen = [False] * 10

            for i in range(9):
                value = board[i][j]

                if value == ".":
                    continue

                num = int(value)

                if seen[num]:
                    return False

                seen[num] = True

        # Check 3x3 blocks
        for row in range(0, 9, 3):
            for col in range(0, 9, 3):

                seen = [False] * 10

                for i in range(3):
                    for j in range(3):

                        value = board[row + i][col + j]

                        if value == ".":
                            continue

                        num = int(value)

                        if seen[num]:
                            return False

                        seen[num] = True

        return True

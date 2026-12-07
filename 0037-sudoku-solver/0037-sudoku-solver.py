class Solution:
    def solveSudoku(self, board: list[list[str]]) -> None:

        FULL = (1 << 9) - 1

        rows = [0] * 9
        cols = [0] * 9
        boxes = [0] * 9
        empty = []

        for r in range(9):
            for c in range(9):
                num = board[r][c]

                if num == ".":
                    empty.append((r, c))
                else:
                    bit = 1 << (int(num) - 1)
                    b = (r // 3) * 3 + c // 3

                    rows[r] |= bit
                    cols[c] |= bit
                    boxes[b] |= bit

        def solve(pos):
            if pos == len(empty):
                return True

            best = pos
            min_count = 10

            for k in range(pos, len(empty)):
                r, c = empty[k]
                b = (r // 3) * 3 + c // 3

                mask = FULL & ~(rows[r] | cols[c] | boxes[b])
                count = mask.bit_count()

                if count == 0:
                    return False

                if count < min_count:
                    min_count = count
                    best = k

                if count == 1:
                    break

            empty[pos], empty[best] = empty[best], empty[pos]

            r, c = empty[pos]
            b = (r // 3) * 3 + c // 3

            mask = FULL & ~(rows[r] | cols[c] | boxes[b])

            while mask:
                bit = mask & -mask
                mask ^= bit

                rows[r] |= bit
                cols[c] |= bit
                boxes[b] |= bit

                board[r][c] = str(bit.bit_length())

                if solve(pos + 1):
                    return True

                rows[r] ^= bit
                cols[c] ^= bit
                boxes[b] ^= bit
                board[r][c] = "."

            empty[pos], empty[best] = empty[best], empty[pos]

            return False

        solve(0)
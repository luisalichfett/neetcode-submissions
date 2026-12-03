import re
from typing import List

valid_pattern = re.compile(r"[1-9.]+")

digits_only = re.compile(r"[1-9]")


class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        if not isinstance(board, List) or len(board) != 9:
            return False

        if any(not isinstance(row, List) or len(row) != 9 for row in board):
            return False

        if any(
            not isinstance(item, str) or not bool(valid_pattern.fullmatch(item))
            for row in board
            for item in row
        ):
            return False

        i = 0
        while i < 9:
            unique_digits = []

            j = 0
            while j < 9:
                if digits_only.fullmatch(board[i][j]):
                    if board[i][j] not in unique_digits:
                        unique_digits.append(board[i][j])
                    else:
                        return False
                j += 1

            i += 1

        i = 0
        while i < 9:
            unique_digits = []

            j = 0
            while j < 9:
                if digits_only.fullmatch(board[j][i]):
                    if board[j][i] not in unique_digits:
                        unique_digits.append(board[j][i])
                    else:
                        return False
                j += 1

            i += 1

        i = 3
        unique_digits = []
        while i < 10:
            count = 0

            j = 0
            while j < 9:
                k = i - 3
                while k < i:
                    if digits_only.fullmatch(board[j][k]):
                        if board[j][k] not in unique_digits:
                            unique_digits.append(board[j][k])
                        else:
                            return False
                    if count < 8:
                        count += 1
                    else:
                        count = 0
                        unique_digits = []

                    k += 1

                j += 1

            i += 3

        return True


if __name__ == "__main__":
    solution = Solution()

    case_1 = [
        ["1", "2", ".", ".", "3", ".", ".", ".", "."],
        ["4", ".", ".", "5", ".", ".", ".", ".", "."],
        [".", "9", "8", ".", ".", ".", ".", ".", "3"],
        ["5", ".", ".", ".", "6", ".", ".", ".", "4"],
        [".", ".", ".", "8", ".", "3", ".", ".", "5"],
        ["7", ".", ".", ".", "2", ".", ".", ".", "6"],
        [".", ".", ".", ".", ".", ".", "2", ".", "."],
        [".", ".", ".", "4", "1", "9", ".", ".", "8"],
        [".", ".", ".", ".", "8", ".", ".", "7", "9"],
    ]

    case_2 = [
        ["1", "2", ".", ".", "3", ".", ".", ".", "."],
        ["4", ".", ".", "5", ".", ".", ".", ".", "."],
        [".", "9", "1", ".", ".", ".", ".", ".", "3"],
        ["5", ".", ".", ".", "6", ".", ".", ".", "4"],
        [".", ".", ".", "8", ".", "3", ".", ".", "5"],
        ["7", ".", ".", ".", "2", ".", ".", ".", "6"],
        [".", ".", ".", ".", ".", ".", "2", ".", "."],
        [".", ".", ".", "4", "1", "9", ".", ".", "8"],
        [".", ".", ".", ".", "8", ".", ".", "7", "9"],
    ]

    case_3 = [
        ["5", "3", "4", "6", "7", "8", "9", "1", "2"],
        ["6", "7", "2", "1", "9", "5", "3", "4", "8"],
        ["1", "9", "8", "3", "4", "2", "5", "6", "7"],
        ["8", "5", "9", "7", "6", "1", "4", "2", "3"],
        ["4", "2", "6", "8", "5", "3", "7", "9", "1"],
        ["7", "1", "3", "9", "2", "4", "8", "5", "6"],
        ["9", "6", "1", "5", "3", "7", "2", "8", "4"],
        ["2", "8", "7", "4", "1", "9", "6", "3", "5"],
        ["3", "4", "5", "2", "8", "6", "1", "7", "9"],
    ]

    print(solution.isValidSudoku(case_1))
    print(solution.isValidSudoku(case_2))
    print(solution.isValidSudoku(case_3))

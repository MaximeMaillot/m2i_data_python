valid_sudoku = [
    [5, 3, 4, 6, 7, 8, 9, 1, 2],
    [6, 7, 2, 1, 9, 5, 3, 4, 8],
    [1, 9, 8, 3, 4, 2, 5, 6, 7],
    [8, 5, 9, 7, 6, 1, 4, 2, 3],
    [4, 2, 6, 8, 5, 3, 7, 9, 1],
    [7, 1, 3, 9, 2, 4, 8, 5, 6],
    [9, 6, 1, 5, 3, 7, 2, 8, 4],
    [2, 8, 7, 4, 1, 9, 6, 3, 5],
    [3, 4, 5, 2, 8, 6, 1, 7, 9],
]

invalid_sudoku = [
    [5, 3, 5, 6, 5, 8, 9, 1, 2],
    [6, 7, 2, 1, 9, 5, 3, 4, 8],
    [1, 9, 8, 3, 4, 2, 5, 6, 7],
    [8, 5, 9, 7, 6, 1, 4, 2, 3],
    [4, 2, 6, 8, 5, 3, 7, 9, 1],
    [7, 1, 3, 9, 2, 4, 8, 5, 6],
    [9, 6, 1, 5, 3, 7, 2, 8, 4],
    [2, 8, 7, 4, 1, 9, 6, 3, 5],
    [3, 4, 5, 2, 8, 6, 1, 3, 9],
]


def get_solution() -> set[int]:
    return {1, 2, 3, 4, 5, 6, 7, 8, 9}


def verify(row: list[int]) -> bool:
    return set(row) == get_solution()


def verify_sudoku(sudoku: list[int, int]) -> bool:
    ## Check row size
    if len(sudoku) != 9:
        return False
    ## Check column size
    if any(len(row) != 9 for row in sudoku):
        return False
    is_valid = True
    ## Check row
    for idx, row in enumerate(sudoku):
        if not verify(row):
            print(f"error on row : {idx + 1}")
            is_valid = False
    ## Check column
    for i in range(len(sudoku)):
        col = []
        for j in range(len(sudoku[i])):
            col.append(sudoku[j][i])
        if not verify(col):
            print(f"error on col : {i + 1}")
            is_valid = False
    ## Check 3x3 square
    for i in range(0, len(sudoku), 3):
        for j in range(0, len(sudoku[i]), 3):
            square = []
            for x in range(i, i + 3):
                for y in range(j, j + 3):
                    square.append(sudoku[x][y])
            if not verify(square):
                print(f"error on square : {(i // 3 + 1)}, {(j // 3 + 1)}")
                is_valid = False
    return is_valid


def main():
    print("Sudoku correct : ")
    print(verify_sudoku(valid_sudoku))
    print("Sudoku incorrect : ")
    print(verify_sudoku(invalid_sudoku))


if __name__ == "__main__":
    main()

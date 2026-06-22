"""Connect Four board state and local-game rules."""

from constants import COLUMNS, ROWS


class Board:
    def __init__(self) -> None:
        self.grid = [[0 for _ in range(COLUMNS)] for _ in range(ROWS)]

    def can_play(self, column: int) -> bool:
        return 0 <= column < COLUMNS and self.grid[0][column] == 0

    def drop_piece(self, column: int, player: int) -> int | None:
        """Place a piece in the lowest open row and return that row."""
        if not self.can_play(column):
            return None

        for row in range(ROWS - 1, -1, -1):
            if self.grid[row][column] == 0:
                self.grid[row][column] = player
                return row
        return None

    def is_full(self) -> bool:
        return all(self.grid[0][column] != 0 for column in range(COLUMNS))

    def winning_cells(self, player: int) -> list[tuple[int, int]]:
        directions = ((0, 1), (1, 0), (1, 1), (1, -1))

        for row in range(ROWS):
            for column in range(COLUMNS):
                for row_step, column_step in directions:
                    cells = [
                        (row + row_step * offset, column + column_step * offset)
                        for offset in range(4)
                    ]
                    if all(
                        0 <= check_row < ROWS
                        and 0 <= check_column < COLUMNS
                        and self.grid[check_row][check_column] == player
                        for check_row, check_column in cells
                    ):
                        return cells
        return []

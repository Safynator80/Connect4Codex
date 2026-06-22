from board import Board


MAIN_MENU = "main_menu"
NAME_INPUT = "name_input"
PLAYING = "playing"
GAME_OVER = "game_over"


class Game:
    def __init__(self) -> None:
        self.state = MAIN_MENU
        self.player_names = {1: "Player 1", 2: "Player 2"}
        self.board = Board()
        self.current_player = 1
        self.winner: int | None = None
        self.winning_cells: list[tuple[int, int]] = []
        self.is_draw = False
        self.move_history: list[tuple[int, int, int]] = []

    def start(self, player_one: str, player_two: str) -> None:
        self.player_names = {1: player_one, 2: player_two}
        self.restart()

    def restart(self) -> None:
        self.board = Board()
        self.current_player = 1
        self.winner = None
        self.winning_cells = []
        self.is_draw = False
        self.move_history = []
        self.state = PLAYING

    def play_column(self, column: int) -> tuple[int, int, int] | None:
        if self.state != PLAYING:
            return None

        player = self.current_player
        row = self.board.drop_piece(column, player)
        if row is None:
            return None

        self.move_history.append((row, column, player))

        self.winning_cells = self.board.winning_cells(player)
        if self.winning_cells:
            self.winner = player
            self.state = GAME_OVER
        elif self.board.is_full():
            self.is_draw = True
            self.state = GAME_OVER
        else:
            self.current_player = 2 if self.current_player == 1 else 1
        return row, column, player

    def undo_last_move(self) -> bool:
        if not self.move_history:
            return False

        row, column, player = self.move_history.pop()
        self.board.grid[row][column] = 0
        self.current_player = player
        self.winner = None
        self.winning_cells = []
        self.is_draw = False
        self.state = PLAYING
        return True

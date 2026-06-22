import pygame

from button import Button
from constants import (
    BACKGROUND,
    BOARD_BLUE,
    BOARD_EDGE,
    CELL_SIZE,
    COLUMNS,
    EMPTY_SLOT,
    HEIGHT,
    MUTED_TEXT,
    OVERLAY,
    PLAYER_ONE,
    PLAYER_TWO,
    ROWS,
    TEXT,
    TOP_BAR_HEIGHT,
    WIDTH,
    WIN_HIGHLIGHT,
)
from game import GAME_OVER, MAIN_MENU, NAME_INPUT, PLAYING, Game
from input_box import InputBox


def draw_text(screen: pygame.Surface, text: str, font: pygame.font.Font, y: int, color: tuple[int, int, int] = TEXT) -> None:
    rendered = font.render(text, True, color)
    screen.blit(rendered, rendered.get_rect(center=(WIDTH // 2, y)))


def draw_board(
    screen: pygame.Surface,
    game: Game,
    hover_column: int | None,
    animation: dict[str, int] | None,
    action_buttons: list[Button],
    action_font: pygame.font.Font,
) -> None:
    pygame.draw.rect(screen, BACKGROUND, (0, 0, WIDTH, TOP_BAR_HEIGHT))
    turn_name = game.player_names[game.current_player]
    if game.state == PLAYING:
        turn_label = pygame.font.Font(None, 34).render(f"{turn_name}'s turn", True, TEXT)
        screen.blit(turn_label, (14, 14))
        if hover_column is not None and game.board.can_play(hover_column):
            color = PLAYER_ONE if game.current_player == 1 else PLAYER_TWO
            pygame.draw.circle(screen, color, (hover_column * CELL_SIZE + CELL_SIZE // 2, 75), CELL_SIZE // 2 - 10)

    for button in action_buttons:
        button.draw(screen, action_font)

    pygame.draw.rect(screen, BOARD_BLUE, (0, TOP_BAR_HEIGHT, WIDTH, HEIGHT - TOP_BAR_HEIGHT))
    winning = set(game.winning_cells)
    for row in range(ROWS):
        for column in range(COLUMNS):
            center = (column * CELL_SIZE + CELL_SIZE // 2, TOP_BAR_HEIGHT + row * CELL_SIZE + CELL_SIZE // 2)
            piece = game.board.grid[row][column]
            if animation and (row, column) == (animation["row"], animation["column"]):
                piece = 0
            color = EMPTY_SLOT if piece == 0 else PLAYER_ONE if piece == 1 else PLAYER_TWO
            pygame.draw.circle(screen, color, center, CELL_SIZE // 2 - 8)
            if (row, column) in winning:
                pygame.draw.circle(screen, WIN_HIGHLIGHT, center, CELL_SIZE // 2 - 4, width=4)
    pygame.draw.rect(screen, BOARD_EDGE, (0, TOP_BAR_HEIGHT, WIDTH, HEIGHT - TOP_BAR_HEIGHT), width=4)
    if animation:
        elapsed = pygame.time.get_ticks() - animation["started"]
        progress = min(elapsed / 220, 1)
        eased_progress = 1 - (1 - progress) * (1 - progress)
        target_y = TOP_BAR_HEIGHT + animation["row"] * CELL_SIZE + CELL_SIZE // 2
        y = 40 + (target_y - 40) * eased_progress
        color = PLAYER_ONE if animation["player"] == 1 else PLAYER_TWO
        pygame.draw.circle(
            screen,
            color,
            (animation["column"] * CELL_SIZE + CELL_SIZE // 2, round(y)),
            CELL_SIZE // 2 - 8,
        )


def draw_menu(screen: pygame.Surface, title_font: pygame.font.Font, button_font: pygame.font.Font, buttons: list[Button]) -> None:
    screen.fill(BACKGROUND)
    draw_text(screen, "CONNECT 4", title_font, 130)
    draw_text(screen, "Local two-player game", pygame.font.Font(None, 28), 180, MUTED_TEXT)
    for button in buttons:
        button.draw(screen, button_font)


def draw_name_input(screen: pygame.Surface, title_font: pygame.font.Font, font: pygame.font.Font, boxes: list[InputBox], buttons: list[Button]) -> None:
    screen.fill(BACKGROUND)
    draw_text(screen, "Name your players", title_font, 90)
    draw_text(screen, "Leave a field blank to use its default name.", pygame.font.Font(None, 26), 132, MUTED_TEXT)
    for box in boxes:
        box.draw(screen, font, pygame.font.Font(None, 26))
    for button in buttons:
        button.draw(screen, font)


def draw_game_over(screen: pygame.Surface, game: Game, title_font: pygame.font.Font, button_font: pygame.font.Font, buttons: list[Button]) -> None:
    overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    overlay.fill(OVERLAY)
    screen.blit(overlay, (0, 0))
    message = "It's a draw!" if game.is_draw else f"{game.player_names[game.winner]} wins!"
    draw_text(screen, message, title_font, 230)
    draw_text(screen, "Play again or return to the menu.", pygame.font.Font(None, 28), 275, MUTED_TEXT)
    for button in buttons:
        button.draw(screen, button_font)


def main() -> None:
    pygame.init()
    pygame.display.set_caption("Connect Four")
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    clock = pygame.time.Clock()
    title_font = pygame.font.Font(None, 64)
    button_font = pygame.font.Font(None, 32)
    game = Game()
    animation: dict[str, int] | None = None
    name_boxes = [
        InputBox(pygame.Rect(155, 205, 320, 52), "Player 1 (red)", "Player 1"),
        InputBox(pygame.Rect(155, 310, 320, 52), "Player 2 (yellow)", "Player 2"),
    ]
    menu_buttons = [Button(pygame.Rect(185, 245, 260, 60), "Player vs. Player"), Button(pygame.Rect(185, 330, 260, 60), "Quit")]
    name_buttons = [Button(pygame.Rect(170, 420, 140, 55), "Back"), Button(pygame.Rect(320, 420, 140, 55), "Start")]
    end_buttons = [Button(pygame.Rect(170, 330, 140, 55), "Restart"), Button(pygame.Rect(320, 330, 140, 55), "Menu")]
    action_buttons = [
        Button(pygame.Rect(306, 12, 76, 32), "Undo"),
        Button(pygame.Rect(388, 12, 76, 32), "Reset"),
        Button(pygame.Rect(470, 12, 68, 32), "Menu"),
        Button(pygame.Rect(544, 12, 72, 32), "Quit"),
    ]
    running = True

    while running:
        if animation and pygame.time.get_ticks() - animation["started"] >= 220:
            animation = None
        hover_column = None
        mouse_x, mouse_y = pygame.mouse.get_pos()
        if game.state == PLAYING and TOP_BAR_HEIGHT <= mouse_y < HEIGHT:
            hover_column = mouse_x // CELL_SIZE

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_r and game.state in (PLAYING, GAME_OVER):
                    game.restart()
                    animation = None
                elif event.key == pygame.K_m and game.state in (PLAYING, GAME_OVER):
                    game.state = MAIN_MENU
                    animation = None
                elif event.key == pygame.K_RETURN and game.state == NAME_INPUT:
                    game.start(name_boxes[0].value, name_boxes[1].value)
                elif event.key == pygame.K_z and game.state in (PLAYING, GAME_OVER):
                    game.undo_last_move()
                    animation = None

            if game.state == MAIN_MENU:
                if menu_buttons[0].is_clicked(event):
                    game.state = NAME_INPUT
                elif menu_buttons[1].is_clicked(event):
                    running = False
            elif game.state == NAME_INPUT:
                for box in name_boxes:
                    box.handle_event(event)
                if name_buttons[0].is_clicked(event):
                    game.state = MAIN_MENU
                elif name_buttons[1].is_clicked(event):
                    game.start(name_boxes[0].value, name_boxes[1].value)
            elif game.state == PLAYING and animation is None:
                if action_buttons[0].is_clicked(event):
                    game.undo_last_move()
                elif action_buttons[1].is_clicked(event):
                    game.restart()
                elif action_buttons[2].is_clicked(event):
                    game.state = MAIN_MENU
                elif action_buttons[3].is_clicked(event):
                    running = False
                elif event.type == pygame.MOUSEBUTTONUP and event.button == 1 and event.pos[1] >= TOP_BAR_HEIGHT:
                    move = game.play_column(event.pos[0] // CELL_SIZE)
                    if move:
                        row, column, player = move
                        animation = {"row": row, "column": column, "player": player, "started": pygame.time.get_ticks()}
            elif game.state == GAME_OVER and animation is None:
                if end_buttons[0].is_clicked(event):
                    game.restart()
                elif end_buttons[1].is_clicked(event):
                    game.state = MAIN_MENU

        if game.state == MAIN_MENU:
            draw_menu(screen, title_font, button_font, menu_buttons)
        elif game.state == NAME_INPUT:
            draw_name_input(screen, title_font, button_font, name_boxes, name_buttons)
        else:
            draw_board(screen, game, hover_column, animation, action_buttons, pygame.font.Font(None, 20))
            if game.state == GAME_OVER and animation is None:
                draw_game_over(screen, game, title_font, button_font, end_buttons)

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()


if __name__ == "__main__":
    main()

import pygame

from constants import (
    BACKGROUND,
    BLUE,
    CELL_SIZE,
    COLUMNS,
    EMPTY_SLOT,
    HEIGHT,
    ROWS,
    WIDTH,
)


def draw_board(screen: pygame.Surface) -> None:
    screen.fill(BACKGROUND)

    for row in range(ROWS):
        for column in range(COLUMNS):
            x = column * CELL_SIZE
            y = row * CELL_SIZE
            pygame.draw.rect(screen, BLUE, (x, y, CELL_SIZE, CELL_SIZE))
            pygame.draw.circle(
                screen,
                EMPTY_SLOT,
                (x + CELL_SIZE // 2, y + CELL_SIZE // 2),
                CELL_SIZE // 2 - 8,
            )


def main() -> None:
    pygame.init()
    pygame.display.set_caption("Connect Four")
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    clock = pygame.time.Clock()

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        draw_board(screen)
        pygame.display.flip()
        clock.tick(60)

    pygame.quit()


if __name__ == "__main__":
    main()

import pygame

from constants import BUTTON, INPUT_PLACEHOLDER, INPUT_TEXT, MUTED_TEXT, TEXT


class InputBox:
    def __init__(self, rect: pygame.Rect, label: str, default: str) -> None:
        self.rect = rect
        self.label = label
        self.default = default
        self.text = ""
        self.active = False

    @property
    def value(self) -> str:
        return self.text.strip() or self.default

    def handle_event(self, event: pygame.event.Event) -> None:
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            self.active = self.rect.collidepoint(event.pos)
        elif event.type == pygame.KEYDOWN and self.active:
            if event.key == pygame.K_BACKSPACE:
                self.text = self.text[:-1]
            elif event.key not in (pygame.K_RETURN, pygame.K_ESCAPE) and event.unicode.isprintable():
                self.text = self.text[:18] + event.unicode

    def draw(self, screen: pygame.Surface, font: pygame.font.Font, label_font: pygame.font.Font) -> None:
        label = label_font.render(self.label, True, TEXT)
        screen.blit(label, (self.rect.x, self.rect.y - 30))
        border = BUTTON if self.active else MUTED_TEXT
        pygame.draw.rect(screen, (255, 255, 255), self.rect, border_radius=8)
        pygame.draw.rect(screen, border, self.rect, width=3, border_radius=8)
        content = self.text or self.default
        color = INPUT_TEXT if self.text else INPUT_PLACEHOLDER
        rendered = font.render(content, True, color)
        screen.blit(rendered, (self.rect.x + 14, self.rect.y + (self.rect.height - rendered.get_height()) // 2))

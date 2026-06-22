import pygame

from constants import BUTTON, BUTTON_DISABLED, BUTTON_HOVER, TEXT


class Button:
    def __init__(self, rect: pygame.Rect, label: str, enabled: bool = True) -> None:
        self.rect = rect
        self.label = label
        self.enabled = enabled

    def is_clicked(self, event: pygame.event.Event) -> bool:
        return (
            self.enabled
            and event.type == pygame.MOUSEBUTTONUP
            and event.button == 1
            and self.rect.collidepoint(event.pos)
        )

    def draw(self, screen: pygame.Surface, font: pygame.font.Font) -> None:
        hovered = self.enabled and self.rect.collidepoint(pygame.mouse.get_pos())
        color = BUTTON_HOVER if hovered else BUTTON if self.enabled else BUTTON_DISABLED
        pygame.draw.rect(screen, color, self.rect, border_radius=12)
        label = font.render(self.label, True, TEXT)
        screen.blit(label, label.get_rect(center=self.rect.center))

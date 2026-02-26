from __future__ import annotations

from typing import Tuple


def run_pygame_demo(window_size: Tuple[int, int] = (900, 600)) -> None:
    try:
        import pygame
    except ModuleNotFoundError as exc:
        raise SystemExit(
            "pygame is not installed. Install it with: pip install pygame\n"
            "Then run: python main.py --pygame"
        ) from exc

    pygame.init()
    screen = pygame.display.set_mode(window_size)
    pygame.display.set_caption("Blackjack (pygame demo)")

    font = pygame.font.Font(None, 32)
    clock = pygame.time.Clock()

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                running = False

        screen.fill((20, 120, 60))

        title = font.render("Pygame demo (ESC to quit)", True, (255, 255, 255))
        hint = font.render(
            "Next step: render your game state here.", True, (255, 255, 255)
        )
        screen.blit(title, (24, 24))
        screen.blit(hint, (24, 60))

        pygame.draw.rect(screen, (245, 245, 245), pygame.Rect(24, 120, 120, 170), 0)
        pygame.draw.rect(
            screen, (245, 245, 245), pygame.Rect(160, 120, 120, 170), 0
        )
        pygame.draw.rect(screen, (20, 20, 20), pygame.Rect(24, 120, 120, 170), 2)
        pygame.draw.rect(screen, (20, 20, 20), pygame.Rect(160, 120, 120, 170), 2)
        screen.blit(font.render("A♠", True, (10, 10, 10)), (40, 140))
        screen.blit(font.render("10♥", True, (180, 20, 20)), (176, 140))

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()

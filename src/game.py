import pygame
from constants import *
from board import Board

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("2048")
        self.clock = pygame.time.Clock()

        self.board = Board()
        self.font = pygame.font.SysFont("arial", 30, bold=True)

    def draw(self):
        self.screen.fill(BACKGROUND_COLOR)

        # Dibujar tablero
        for i in range(ROWS):
            for j in range(COLS):
                value = self.board.grid[i][j]
                color = TILE_COLORS.get(value, EMPTY_TILE_COLOR)

                x = j * TILE_SIZE + MARGIN
                y = i * TILE_SIZE + MARGIN + 100

                pygame.draw.rect(
                    self.screen,
                    color,
                    (x, y, TILE_SIZE - MARGIN, TILE_SIZE - MARGIN),
                    border_radius=8
                )

                if value != 0:
                    text = self.font.render(str(value), True, FONT_COLOR)
                    text_rect = text.get_rect(center=(x + TILE_SIZE // 2, y + TILE_SIZE // 2))
                    self.screen.blit(text, text_rect)

        # Score
        score_text = self.font.render(f"Score: {self.board.score}", True, (0, 0, 0))
        self.screen.blit(score_text, (10, 30))

        pygame.display.update()

    def handle_input(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                self.board.move("left")
            elif event.key == pygame.K_RIGHT:
                self.board.move("right")
            elif event.key == pygame.K_UP:
                self.board.move("up")
            elif event.key == pygame.K_DOWN:
                self.board.move("down")

    def run(self):
        running = True

        while running:
            self.clock.tick(60)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                self.handle_input(event)

            self.draw()

            if self.board.is_game_over():
                print("GAME OVER")
                running = False

            if self.board.is_win():
                print("GANASTE!")

        pygame.quit()
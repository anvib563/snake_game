import pygame
import random

# Constants
SNAKE_SPEED = 15
WINDOW_X = 720
WINDOW_Y = 480
BLOCK_SIZE = 10

# Colors
BLACK = pygame.Color(0, 0, 0)
WHITE = pygame.Color(255, 255, 255)
RED = pygame.Color(255, 0, 0)
GREEN = pygame.Color(0, 255, 0)
DARK_GREEN = pygame.Color(0, 150, 0)
LIGHT_RED = pygame.Color(200, 0, 0)

# Initialize Pygame
pygame.init()

# Snake class
class Snake:
    def __init__(self):
        self.position = [100, 50]
        self.body = [[100, 50], [90, 50], [80, 50], [70, 50]]
        self.direction = 'RIGHT'
        self.change_to = self.direction
        self.score = 0

    def change_direction(self, new_direction):
        # Prevent snake from moving in the opposite direction instantly
        if (new_direction == 'UP' and self.direction != 'DOWN') or \
           (new_direction == 'DOWN' and self.direction != 'UP') or \
           (new_direction == 'LEFT' and self.direction != 'RIGHT') or \
           (new_direction == 'RIGHT' and self.direction != 'LEFT'):
            self.change_to = new_direction

    def move(self, fruit_position):
        self.direction = self.change_to

        if self.direction == 'UP':
            self.position[1] -= BLOCK_SIZE
        elif self.direction == 'DOWN':
            self.position[1] += BLOCK_SIZE
        elif self.direction == 'LEFT':
            self.position[0] -= BLOCK_SIZE
        elif self.direction == 'RIGHT':
            self.position[0] += BLOCK_SIZE

        # Insert new position at the beginning of the body list
        self.body.insert(0, list(self.position))

        # Check if snake has eaten the fruit
        if self.position == fruit_position:
            self.score += 10
            return True  # Fruit eaten
        else:
            self.body.pop()  # Remove last segment if no fruit eaten
            return False

    def get_score(self):
        return self.score

    def get_body(self):
        return self.body

# Fruit class
class Fruit:
    def __init__(self):
        self.position = [0, 0]
        self.spawned = False

    def spawn(self, snake_body):
        if not self.spawned:
            while True:
                new_position = [
                    random.randrange(0, WINDOW_X // BLOCK_SIZE) * BLOCK_SIZE,
                    random.randrange(0, WINDOW_Y // BLOCK_SIZE) * BLOCK_SIZE
                ]
                if new_position not in snake_body:
                    self.position = new_position
                    self.spawned = True
                    break

    def set_spawned(self, value):
        self.spawned = value

# Game class
class Game:
    def __init__(self):
        self.snake = Snake()
        self.fruit = Fruit()
        self.fruit.spawn(self.snake.get_body())  # Spawn fruit initially
        self.game_window = pygame.display.set_mode((WINDOW_X, WINDOW_Y))
        pygame.display.set_caption('Snake Game')
        self.fps = pygame.time.Clock()

        # Game state: 'start', 'running', 'paused', 'game_over'
        self.state = 'start'

        # Speed and high score
        self.speed = SNAKE_SPEED
        self.high_score = 0

        # Buttons (moved lower for start screen: start at y=300, quit at y=360)
        self.start_button = pygame.Rect(WINDOW_X//2 - 70, WINDOW_Y//2 + 60, 140, 50)  # Slightly wider for uniqueness
        self.pause_button = pygame.Rect(WINDOW_X - 130, 10, 120, 40)
        self.restart_button = pygame.Rect(WINDOW_X//2 - 60, WINDOW_Y//2, 120, 50)
        self.quit_button = pygame.Rect(WINDOW_X//2 - 70, WINDOW_Y//2 + 120, 140, 50)  # Slightly wider for uniqueness

        self.font = pygame.font.SysFont('times new roman', 30)

    def reset_game(self):
        self.snake = Snake()
        self.fruit = Fruit()
        self.fruit.spawn(self.snake.get_body())
        self.speed = SNAKE_SPEED
        self.state = 'running'

    def update_speed(self):
        level = self.snake.score // 50
        self.speed = SNAKE_SPEED + (level * 1)  # Increase speed gradually

    def draw_button(self, rect, text, color_bg, color_text, border_color=WHITE, border_width=3):
        # Draw background
        pygame.draw.rect(self.game_window, color_bg, rect)
        # Draw border for unique, outlined look
        pygame.draw.rect(self.game_window, border_color, rect, border_width)
        # Draw text
        text_surface = self.font.render(text, True, color_text)
        text_rect = text_surface.get_rect(center=rect.center)
        self.game_window.blit(text_surface, text_rect)

    def draw_instructions(self):
        instruction_font = pygame.font.SysFont('times new roman', 18)
        instructions = [
            "Arrow keys or WASD to move",
            "P to pause/resume",
            "Eat the red fruit to grow",
            "Avoid walls and your body!"
        ]
        y_start = WINDOW_Y // 2 - 50  # Adjusted to 190 for better spacing
        for i, instr in enumerate(instructions):
            text_surf = instruction_font.render(instr, True, WHITE)
            text_rect = text_surf.get_rect(center=(WINDOW_X//2, y_start + i*25))
            self.game_window.blit(text_surf, text_rect)

    def show_message_center(self, message, color):
        font = pygame.font.SysFont('times new roman', 40)
        surface = font.render(message, True, color)
        rect = surface.get_rect(center=(WINDOW_X//2, WINDOW_Y//2 - 120))  # Adjusted to 120 for better spacing on start screen
        self.game_window.blit(surface, rect)

    def show_score(self):
        score_font = pygame.font.SysFont('times new roman', 20)
        score_surface = score_font.render(f'Score: {self.snake.get_score()}  High: {self.high_score}', True, WHITE)
        self.game_window.blit(score_surface, (10, 10))

    def run(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    quit()

                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        pygame.quit()
                        quit()

                    elif self.state == 'running':
                        if event.key in (pygame.K_UP, pygame.K_w):
                            self.snake.change_direction('UP')
                        elif event.key in (pygame.K_DOWN, pygame.K_s):
                            self.snake.change_direction('DOWN')
                        elif event.key in (pygame.K_LEFT, pygame.K_a):
                            self.snake.change_direction('LEFT')
                        elif event.key in (pygame.K_RIGHT, pygame.K_d):
                            self.snake.change_direction('RIGHT')
                        elif event.key == pygame.K_p:
                            self.state = 'paused'

                    elif self.state == 'paused':
                        if event.key == pygame.K_p:
                            self.state = 'running'

                elif event.type == pygame.MOUSEBUTTONDOWN:
                    mouse_pos = event.pos
                    if self.state == 'start':
                        if self.start_button.collidepoint(mouse_pos):
                            self.state = 'running'
                        elif self.quit_button.collidepoint(mouse_pos):
                            pygame.quit()
                            quit()
                    elif self.state == 'running':
                        if self.pause_button.collidepoint(mouse_pos):
                            self.state = 'paused'
                    elif self.state == 'paused':
                        if self.pause_button.collidepoint(mouse_pos):
                            self.state = 'running'
                        elif self.restart_button.collidepoint(mouse_pos):
                            self.reset_game()
                        elif self.quit_button.collidepoint(mouse_pos):
                            pygame.quit()
                            quit()
                    elif self.state == 'game_over':
                        if self.restart_button.collidepoint(mouse_pos):
                            self.reset_game()
                        elif self.quit_button.collidepoint(mouse_pos):
                            pygame.quit()
                            quit()

            self.game_window.fill(BLACK)

            if self.state == 'start':
                self.show_message_center('Welcome to Snake!', WHITE)
                self.draw_instructions()
                # Unique styling: Start button with dark green bg, black text, white border
                self.draw_button(self.start_button, 'Start Game', DARK_GREEN, BLACK, WHITE, 3)
                # Unique styling: Quit button with light red bg, white text, black border
                self.draw_button(self.quit_button, 'Quit', LIGHT_RED, WHITE, BLACK, 3)

            elif self.state == 'running':
                fruit_eaten = self.snake.move(self.fruit.position)
                if fruit_eaten:
                    self.fruit.set_spawned(False)
                    if self.snake.score > self.high_score:
                        self.high_score = self.snake.score
                self.fruit.spawn(self.snake.get_body())
                self.update_speed()

                # Draw snake and fruit
                for pos in self.snake.get_body():
                    pygame.draw.rect(self.game_window, GREEN, pygame.Rect(pos[0], pos[1], BLOCK_SIZE, BLOCK_SIZE))
                pygame.draw.rect(self.game_window, RED, pygame.Rect(self.fruit.position[0], self.fruit.position[1], BLOCK_SIZE, BLOCK_SIZE))

                # Draw pause button (with border for consistency)
                self.draw_button(self.pause_button, 'Pause', RED, WHITE, BLACK, 2)

                # Check game over
                head_x, head_y = self.snake.position
                if (head_x < 0 or head_x >= WINDOW_X or
                    head_y < 0 or head_y >= WINDOW_Y or
                    self.snake.position in self.snake.get_body()[1:]):
                    self.state = 'game_over'

                self.show_score()

            elif self.state == 'paused':
                # Draw snake and fruit static
                for pos in self.snake.get_body():
                    pygame.draw.rect(self.game_window, GREEN, pygame.Rect(pos[0], pos[1], BLOCK_SIZE, BLOCK_SIZE))
                pygame.draw.rect(self.game_window, RED, pygame.Rect(self.fruit.position[0], self.fruit.position[1], BLOCK_SIZE, BLOCK_SIZE))

                # Buttons with borders for uniqueness
                self.draw_button(self.pause_button, 'Resume', GREEN, BLACK, WHITE, 2)
                self.draw_button(self.restart_button, 'Restart', RED, WHITE, BLACK, 2)
                self.draw_button(self.quit_button, 'Quit', RED, WHITE, BLACK, 2)
                self.show_message_center('Game Paused', WHITE)
                self.show_score()

            elif self.state == 'game_over':
                # Draw snake and fruit static for final view
                for pos in self.snake.get_body():
                    pygame.draw.rect(self.game_window, GREEN, pygame.Rect(pos[0], pos[1], BLOCK_SIZE, BLOCK_SIZE))
                pygame.draw.rect(self.game_window, RED, pygame.Rect(self.fruit.position[0], self.fruit.position[1], BLOCK_SIZE, BLOCK_SIZE))
                
                # Buttons with borders for uniqueness
                self.draw_button(self.restart_button, 'Restart', GREEN, BLACK, WHITE, 2)
                self.draw_button(self.quit_button, 'Quit', RED, WHITE, BLACK, 2)
                
                self.show_score()
                self.show_message_center(f'Game Over! Score: {self.snake.get_score()}  High: {self.high_score}', RED)

            pygame.display.update()
            self.fps.tick(self.speed)

# Run the game
if __name__ == "__main__":
    game = Game()
    game.run()
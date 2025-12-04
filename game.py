import pygame
from command import Command
from freeze_tetromino import FreezeTetromino, FreezeTetrominoZ
from grid import Grid
from resources.ui import UI
from tetromino_factory import (
    BombTetrominoFactory,
    FreezeTetrominoFactory,
    NormalTetrominoFactory,
)


class Game:
    """
    Represents a Tetris game.
    """

    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((500, 620))
        self.game_over = False
        self.score = 0
        self.normal_tetromino_factory = NormalTetrominoFactory()
        self.freeze_tetromino_factory = FreezeTetrominoFactory()
        self.bomb_tetromino_factory = BombTetrominoFactory()

        self.grid = Grid()
        self.ui = UI()
        self.tetromino = self.spawn_new_normal_tetromino()
        self.next_tetromino = self.spawn_new_normal_tetromino()
        self.freeze_tetromino: FreezeTetromino | None = None

    def run(self):
        """
        Runs the game.
        """
        event_every_200ms = pygame.USEREVENT + 1
        pygame.time.set_timer(event_every_200ms, 200)
        while True:
            command = None
            if self.freeze_tetromino is not None:
                self.freeze_tetromino.update_effect(self)
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    exit()
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN and self.game_over:
                        self.__init__()
                    if event.key == pygame.K_LEFT and not self.game_over:
                        command = Command.LEFT
                    elif event.key == pygame.K_RIGHT and not self.game_over:
                        command = Command.RIGHT
                    elif event.key == pygame.K_DOWN and not self.game_over:
                        command = Command.DOWN
                        self.update_score(0, 1)
                    elif event.key == pygame.K_UP and not self.game_over:
                        command = Command.UP
                    elif event.key == pygame.K_SPACE and not self.game_over:
                        command = Command.SPACE
                elif event.type == event_every_200ms and not self.game_over:
                    command = Command.DOWN

            self.update(command)
            self.draw()
            pygame.display.update()

    def draw(self):
        """
        Draws the game.
        """
        self.ui.draw(self.screen, self)
        self.grid.draw(self.screen, 10, 10)
        self.tetromino.draw(self.screen, 10, 10)

    def update(self, command: Command):
        """
        Updates the game based on the command.

        :param command: The command to update the game
        """
        self.tetromino.update(command, self)

    def spawn_new_normal_tetromino(self):
        """
        Spawns a new normal tetromino.

        :return: The normal tetromino
        """
        return self.normal_tetromino_factory.create_tetromino()

    def spawn_new_freeze_tetromino(self):
        """
        Spawns a new freeze tetromino.

        :return: The freeze tetromino
        """
        return self.freeze_tetromino_factory.create_tetromino()

    def spawn_new_bomb_tetromino(self):
        """
        Spawns a new bomb tetromino.

        :return: The bomb tetromino
        """
        return self.bomb_tetromino_factory.create_tetromino()

    def check_for_any_full_lines_to_clear(self):
        """
        Checks for any full lines to clear.

        :return: The number of full lines to clear
        """
        return self.grid.check_for_any_full_lines_to_clear()

    def update_score(self, line_cleared: int, move_down_points: int):
        """
        Updates the score based on the number of lines cleared and the points for moving down.

        :param line_cleared: The number of lines cleared
        :param move_down_points: The points for moving down
        """
        self.score += move_down_points
        if line_cleared == 1:
            self.score += 100
        elif line_cleared == 2:
            self.score += 300
        elif line_cleared == 3:
            self.score += 500

import pygame
from command import Command
from resources.colors import Colors
from normal_tetromino import NormalTetromino


class FreezeTetromino(NormalTetromino):
    """
    Represents a freeze tetromino.
    """

    def __init__(self):
        super().__init__()
        self.effect_start_time = None
        self.slowed_down = False
        self.effect_speed = None
        self.effect_duration = None

    def draw(self, screen: pygame.Surface, x_offset: int, y_offset: int):
        """
        Draws the freeze tetromino on the screen.

        :param screen: The screen to draw the freeze tetromino on
        :param x_offset: The x-axis offset
        :param y_offset: The y-axis offset
        """
        for row_index, row in enumerate(self.blocks[self.state]):
            for col_index, block in enumerate(row):
                if block:
                    pygame.draw.rect(
                        screen,
                        Colors.LIGHT_BLUE.value,
                        (
                            (col_index + self.col_offset) * 30 + x_offset,
                            (row_index + self.row_offset) * 30 + y_offset,
                            30 - 1,
                            30 - 1,
                        ),
                    )
                    pygame.draw.rect(
                        screen,
                        self.color,
                        (
                            (col_index + self.col_offset) * 30 + x_offset + 5,
                            (row_index + self.row_offset) * 30 + y_offset + 5,
                            30 - 11,
                            30 - 11,
                        ),
                    )

    def update(self, command: Command, game):
        """
        Updates the freeze tetromino based on the command.

        :param command: The command to update the freeze tetromino
        :param game: The game object
        """
        if command == Command.LEFT:
            self.move_left(game)
        elif command == Command.RIGHT:
            self.move_right(game)
        elif command == Command.DOWN:
            self.move_down(game)
        elif command == Command.UP:
            self.rotate()
        elif command == Command.SPACE:
            self.activate_effect(game)

    def activate_effect(self, game):
        """
        Activates the freeze effect.

        :param game: The game object
        """
        if not self.slowed_down:
            print("freeze effect start")
            self.effect_start_time = pygame.time.get_ticks()
            pygame.time.set_timer(pygame.USEREVENT + 1, self.effect_speed)
            self.slowed_down = True
            game.freeze_tetromino = self

    def update_effect(self, game):
        """
        Updates the freeze effect.

        :param game: The game object
        """
        if self.slowed_down:
            current_time = pygame.time.get_ticks()
            if current_time - self.effect_start_time > self.effect_duration:
                pygame.time.set_timer(pygame.USEREVENT + 1, 200)
                print("freeze effect end")
                self.slowed_down = False
                self.effect_start_time = None
                game.freeze_tetromino = None
                return


class FreezeTetrominoZ(FreezeTetromino):
    """
    Represents a freeze tetromino Z.
    """

    def __init__(self):
        super().__init__()
        self.color = Colors.BLUE.value
        self.effect_speed = 400
        self.effect_duration = 4000
        self.blocks = [
            [
                [1, 1, 0],
                [0, 1, 1],
                [0, 0, 0],
            ],
            [
                [0, 0, 1],
                [0, 1, 1],
                [0, 1, 0],
            ],
            [
                [0, 0, 0],
                [1, 1, 0],
                [0, 1, 1],
            ],
            [
                [0, 1, 0],
                [1, 1, 0],
                [1, 0, 0],
            ],
        ]


class FreezeTetrominoJ(FreezeTetromino):
    """
    Represents a freeze tetromino J.
    """

    def __init__(self):
        super().__init__()
        self.color = Colors.RED.value
        self.effect_speed = 450
        self.effect_duration = 4500
        self.blocks = [
            [
                [1, 0, 0],
                [1, 1, 1],
                [0, 0, 0],
            ],
            [
                [0, 1, 1],
                [0, 1, 0],
                [0, 1, 0],
            ],
            [
                [0, 0, 0],
                [1, 1, 1],
                [0, 0, 1],
            ],
            [
                [0, 1, 0],
                [0, 1, 0],
                [1, 1, 0],
            ],
        ]


class FreezeTetrominoT(FreezeTetromino):
    """
    Represents a freeze tetromino T.
    """

    def __init__(self):
        super().__init__()
        self.color = Colors.CYAN.value
        self.effect_speed = 500
        self.effect_duration = 5000
        self.blocks = [
            [
                [0, 1, 0],
                [1, 1, 1],
                [0, 0, 0],
            ],
            [
                [0, 1, 0],
                [0, 1, 1],
                [0, 1, 0],
            ],
            [
                [0, 0, 0],
                [1, 1, 1],
                [0, 1, 0],
            ],
            [
                [0, 1, 0],
                [1, 1, 0],
                [0, 1, 0],
            ],
        ]


class FreezeTetrominoL(FreezeTetromino):
    """
    Represents a freeze tetromino L.
    """

    def __init__(self):
        super().__init__()
        self.color = Colors.GREEN.value
        self.effect_speed = 550
        self.effect_duration = 5500
        self.blocks = [
            [
                [0, 0, 1],
                [1, 1, 1],
                [0, 0, 0],
            ],
            [
                [0, 1, 0],
                [0, 1, 0],
                [0, 1, 1],
            ],
            [
                [0, 0, 0],
                [1, 1, 1],
                [1, 0, 0],
            ],
            [
                [1, 1, 0],
                [0, 1, 0],
                [0, 1, 0],
            ],
        ]


class FreezeTetrominoS(FreezeTetromino):
    """
    Represents a freeze tetromino S.
    """

    def __init__(self):
        super().__init__()
        self.color = Colors.PURPLE.value
        self.effect_speed = 600
        self.effect_duration = 6000
        self.blocks = [
            [
                [0, 1, 1],
                [1, 1, 0],
                [0, 0, 0],
            ],
            [
                [0, 1, 0],
                [0, 1, 1],
                [0, 0, 1],
            ],
            [
                [0, 0, 0],
                [0, 1, 1],
                [1, 1, 0],
            ],
            [
                [1, 0, 0],
                [1, 1, 0],
                [0, 1, 0],
            ],
        ]


class FreezeTetrominoO(FreezeTetromino):
    """
    Represents a freeze tetromino O.
    """

    def __init__(self):
        super().__init__()
        self.color = Colors.YELLOW.value
        self.effect_speed = 650
        self.effect_duration = 6500
        self.blocks = [
            [
                [1, 1],
                [1, 1],
            ]
        ]


class FreezeTetrominoI(FreezeTetromino):
    """
    Represents a freeze tetromino I.
    """

    def __init__(self):
        super().__init__()
        self.color = Colors.ORANGE.value
        self.effect_speed = 700
        self.effect_duration = 7000
        self.blocks = [
            [
                [0, 1, 0, 0],
                [0, 1, 0, 0],
                [0, 1, 0, 0],
                [0, 1, 0, 0],
            ],
            [
                [0, 0, 0, 0],
                [1, 1, 1, 1],
                [0, 0, 0, 0],
                [0, 0, 0, 0],
            ],
        ]

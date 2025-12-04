import pygame
from command import Command
from normal_tetromino import NormalTetromino
from resources.colors import Colors


class BombTetromino(NormalTetromino):
    """
    Represents a bomb tetromino.
    """

    def __init__(self):
        self.state = 0
        self.col_offset = 4
        self.row_offset = 0

    def draw(self, screen: pygame.Surface, x_offset: int, y_offset: int):
        """
        Draws the bomb tetromino on the screen.

        :param screen: The screen to draw the bomb tetromino on
        :param x_offset: The x-axis offset
        :param y_offset: The y-axis offset
        """
        for row_index, row in enumerate(self.blocks[self.state]):
            for col_index, block in enumerate(row):
                if block:
                    pygame.draw.rect(
                        screen,
                        self.color,
                        (
                            (col_index + self.col_offset) * 30 + x_offset,
                            (row_index + self.row_offset) * 30 + y_offset,
                            30 - 1,
                            30 - 1,
                        ),
                    )

    def lock_tetromino(self, game):
        """
        Copies a fixed tetromino block into the grid.

        :param game: The game object
        """
        for row_index, row in enumerate(self.blocks[self.state]):
            for col_index, block in enumerate(row):
                if block:
                    game.grid.blocks[row_index + self.row_offset][
                        col_index + self.col_offset
                    ] = 0
                    if row_index + self.row_offset - 1 <= 9:
                        game.grid.blocks[row_index + self.row_offset - 1][
                            col_index + self.col_offset
                        ] = 0
                    if row_index + self.row_offset + 1 <= 9:
                        game.grid.blocks[row_index + self.row_offset + 1][
                            col_index + self.col_offset
                        ] = 0
                    if col_index + self.col_offset - 1 <= 19:
                        game.grid.blocks[row_index + self.row_offset][
                            col_index + self.col_offset - 1
                        ] = 0
                    if col_index + self.col_offset + 1 <= 19:
                        game.grid.blocks[row_index + self.row_offset][
                            col_index + self.col_offset + 1
                        ] = 0
        line_cleared = game.check_for_any_full_lines_to_clear()
        game.update_score(line_cleared, 0)


class BombTetrominoZ(BombTetromino):
    """
    Represents a bomb tetromino Z.
    """

    def __init__(self):
        super().__init__()
        self.color = Colors.BLUE_Dark.value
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


class BombTetrominoJ(BombTetromino):
    """
    Represents a bomb tetromino J.
    """

    def __init__(self):
        super().__init__()
        self.color = Colors.RED_Dark.value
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


class BombTetrominoT(BombTetromino):
    """
    Represents a bomb tetromino T.
    """

    def __init__(self):
        super().__init__()
        self.color = Colors.CYAN_Dark.value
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


class BombTetrominoL(BombTetromino):
    """
    Represents a bomb tetromino L.
    """

    def __init__(self):
        super().__init__()
        self.color = Colors.GREEN_Dark.value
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


class BombTetrominoS(BombTetromino):
    """
    Represents a bomb tetromino S.
    """

    def __init__(self):
        super().__init__()
        self.color = Colors.PURPLE_Dark.value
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


class BombTetrominoO(BombTetromino):
    """
    Represents a bomb tetromino O.
    """

    def __init__(self):
        super().__init__()
        self.color = Colors.YELLOW_Dark.value
        self.blocks = [
            [
                [1, 1],
                [1, 1],
            ]
        ]


class BombTetrominoI(BombTetromino):
    """
    Represents a bomb tetromino I.
    """

    def __init__(self):
        super().__init__()
        self.color = Colors.ORANGE_Dark.value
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

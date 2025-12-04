import pygame
from command import Command
from resources.colors import Colors


class NormalTetromino:
    """
    Represents a normal tetromino.
    """

    def __init__(self):
        self.state = 0
        self.col_offset = 4
        self.row_offset = 0

    def draw(self, screen: pygame.Surface, x_offset: int, y_offset: int):
        """
        Draws the tetromino on the screen.

        :param screen: The screen to draw the tetromino on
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

    def update(self, command: Command, game):
        """
        Updates the tetromino based on the command.

        :param command: The command to update the tetromino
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

    def move_left(self, game):
        """
        Moves the tetromino to the left.

        :param game: The game object
        """
        self.col_offset -= 1
        if self.out_of_bounds():
            self.col_offset += 1
        if self.collides_with_other_tetrominos(game):
            self.col_offset += 1

    def move_right(self, game):
        """
        Moves the tetromino to the right.

        :param game: The game object"""
        self.col_offset += 1
        if self.out_of_bounds():
            self.col_offset -= 1
        if self.collides_with_other_tetrominos(game):
            self.col_offset -= 1

    def move_down(self, game):
        """
        Moves the tetromino down.

        :param game: The game object
        """
        self.row_offset += 1

        if self.collides_with_other_tetrominos(game):
            self.row_offset -= 1
            if self.row_offset <= 0:
                print("game over")
                game.game_over = True
                return
            self.lock_tetromino(game)
            game.tetromino = game.next_tetromino
            if game.score / 500 >= game.bomb_tetromino_factory.counter + 1:
                print("spawn new bomb tetromino")
                game.next_tetromino = game.spawn_new_bomb_tetromino()
                game.bomb_tetromino_factory.increment_counter()
            elif game.score / 300 >= game.freeze_tetromino_factory.counter + 1:
                print("spawn new freeze tetromino")
                game.next_tetromino = game.spawn_new_freeze_tetromino()
                game.freeze_tetromino_factory.increment_counter()
            else:
                game.next_tetromino = game.spawn_new_normal_tetromino()
            return

        if self.out_of_bounds():
            self.row_offset -= 1
            self.lock_tetromino(game)
            game.tetromino = game.next_tetromino
            if game.score / 500 >= game.bomb_tetromino_factory.counter + 1:
                print("spawn new bomb tetromino")
                game.next_tetromino = game.spawn_new_bomb_tetromino()
                game.bomb_tetromino_factory.increment_counter()
            elif game.score / 300 >= game.freeze_tetromino_factory.counter + 1:
                print("spawn new freeze tetromino")
                game.next_tetromino = game.spawn_new_freeze_tetromino()
                game.freeze_tetromino_factory.increment_counter()
            else:
                game.next_tetromino = game.spawn_new_normal_tetromino()
            return

    def rotate(self):
        """
        Rotates the tetromino.
        """
        self.state = (self.state + 1) % len(self.blocks)
        if self.out_of_bounds():
            self.state = (self.state - 1) % len(self.blocks)

    def out_of_bounds(self):
        """
        Checks if the tetromino is out of bounds.

        :return: True if the tetromino is out of bounds, False otherwise
        """
        for row_index, row in enumerate(self.blocks[self.state]):
            for col_index, block in enumerate(row):
                if block:
                    if (
                        col_index + self.col_offset < 0
                        or col_index + self.col_offset > 9
                        or row_index + self.row_offset > 19
                    ):
                        return True
        return False

    def lock_tetromino(self, game):
        """
        Copies a fixed tetromino block into the grid.
        """
        for row_index, row in enumerate(self.blocks[self.state]):
            for col_index, block in enumerate(row):
                if block:
                    game.grid.blocks[row_index + self.row_offset][
                        col_index + self.col_offset
                    ] = self.color
        line_cleared = game.check_for_any_full_lines_to_clear()
        game.update_score(line_cleared, 0)

    def collides_with_other_tetrominos(self, game):
        """
        Checks if the tetromino collides with other tetrominos.

        :param game: The game object
        :return: True if the tetromino collides with other tetrominos, False otherwise
        """
        for row_index, row in enumerate(self.blocks[self.state]):
            for col_index, block in enumerate(row):
                if block:
                    if row_index + self.row_offset <= 19:
                        if game.grid.blocks[row_index + self.row_offset][
                            col_index + self.col_offset
                        ]:
                            return True
        return False


class NormalTetrominoZ(NormalTetromino):
    """
    Represents a normal tetromino Z.
    """

    def __init__(self):
        super().__init__()
        self.color = Colors.BLUE.value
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


class NormalTetrominoJ(NormalTetromino):
    """
    Represents a normal tetromino J.
    """

    def __init__(self):
        super().__init__()
        self.color = Colors.RED.value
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


class NormalTetrominoT(NormalTetromino):
    """
    Represents a normal tetromino T.
    """

    def __init__(self):
        super().__init__()
        self.color = Colors.CYAN.value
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


class NormalTetrominoL(NormalTetromino):
    """
    Represents a normal tetromino L.
    """

    def __init__(self):
        super().__init__()
        self.color = Colors.GREEN.value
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


class NormalTetrominoS(NormalTetromino):
    """
    Represents a normal tetromino S.
    """

    def __init__(self):
        super().__init__()
        self.color = Colors.PURPLE.value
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


class NormalTetrominoO(NormalTetromino):
    """
    Represents a normal tetromino O.
    """

    def __init__(self):
        super().__init__()
        self.color = Colors.YELLOW.value
        self.blocks = [
            [
                [1, 1],
                [1, 1],
            ]
        ]


class NormalTetrominoI(NormalTetromino):
    """
    Represents a normal tetromino I.
    """

    def __init__(self):
        super().__init__()
        self.color = Colors.ORANGE.value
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

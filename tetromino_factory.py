from abc import ABC, abstractmethod
import random
from bomb_tetromino import (
    BombTetrominoI,
    BombTetrominoJ,
    BombTetrominoL,
    BombTetrominoO,
    BombTetrominoS,
    BombTetrominoT,
    BombTetrominoZ,
)
from freeze_tetromino import (
    FreezeTetrominoI,
    FreezeTetrominoJ,
    FreezeTetrominoL,
    FreezeTetrominoO,
    FreezeTetrominoS,
    FreezeTetrominoT,
    FreezeTetrominoZ,
)
from normal_tetromino import (
    NormalTetrominoI,
    NormalTetrominoT,
    NormalTetrominoJ,
    NormalTetrominoL,
    NormalTetrominoO,
    NormalTetrominoS,
    NormalTetrominoZ,
)


class TetrominoFactory(ABC):
    """
    Represents a tetromino factory.
    """

    @abstractmethod
    def create_tetromino(self):
        pass


class NormalTetrominoFactory(TetrominoFactory):
    """
    Represents a normal tetromino factory.
    """

    def create_tetromino(self):
        """
        Creates a random normal tetromino.

        :return: A random normal tetromino
        """
        return random.choice(
            [
                NormalTetrominoI(),
                NormalTetrominoT(),
                NormalTetrominoJ(),
                NormalTetrominoL(),
                NormalTetrominoO(),
                NormalTetrominoS(),
                NormalTetrominoZ(),
            ]
        )


class FreezeTetrominoFactory(TetrominoFactory):
    """
    Represents a freeze tetromino factory.
    """

    def __init__(self):
        self.counter = 0

    def create_tetromino(self):
        """
        Creates a random freeze tetromino.

        :return: A random freeze tetromino
        """
        return random.choice(
            [
                FreezeTetrominoI(),
                FreezeTetrominoT(),
                FreezeTetrominoJ(),
                FreezeTetrominoL(),
                FreezeTetrominoO(),
                FreezeTetrominoS(),
                FreezeTetrominoZ(),
            ]
        )

    def increment_counter(self):
        """
        Increments the counter.
        """
        self.counter += 1


class BombTetrominoFactory(TetrominoFactory):
    """
    Represents a bomb tetromino factory.
    """

    def __init__(self):
        self.counter = 0

    def create_tetromino(self):
        """
        Creates a random bomb tetromino.

        :return: A random bomb tetromino
        """
        return random.choice(
            [
                BombTetrominoI(),
                BombTetrominoT(),
                BombTetrominoJ(),
                BombTetrominoL(),
                BombTetrominoO(),
                BombTetrominoS(),
                BombTetrominoZ(),
            ]
        )

    def increment_counter(self):
        """
        Increments the counter.
        """
        self.counter += 1

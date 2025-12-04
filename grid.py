from pygame import Surface, draw


class Grid:
    """
    The grid that contains the blocks.
    """

    def __init__(self):
        self.blocks = [[0 for _ in range(10)] for _ in range(20)]

    def draw(self, screen: Surface, ui_x_offset: int, ui_y_offset: int):
        """
        Draws the grid on the screen.

        :param screen: The screen to draw the grid on
        :param ui_x_offset: The x-axis offset
        :param ui_y_offset: The y-axis offset
        """
        for row_index, row in enumerate(self.blocks):
            for col_index, block in enumerate(row):
                draw.rect(
                    screen,
                    block,
                    (
                        col_index * 30 + ui_x_offset,
                        row_index * 30 + ui_y_offset,
                        30 - 1,
                        30 - 1,
                    ),
                )

    def check_for_any_full_lines_to_clear(self):
        """
        Checks for any full lines to clear.

        :return: The number of full lines to clear
        """
        cleared_lines = 0
        for row_index, row in enumerate(self.blocks):
            if all(row):
                self.blocks.pop(row_index)
                self.blocks.insert(0, [0 for _ in range(10)])
                cleared_lines += 1
        return cleared_lines

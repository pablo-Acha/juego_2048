import random
import copy

SIZE = 4

class Board:
    def __init__(self):
        self.grid = [[0] * SIZE for _ in range(SIZE)]
        self.score = 0
        self.add_new_tile()
        self.add_new_tile()

    def reset(self):
        self.grid = [[0] * SIZE for _ in range(SIZE)]
        self.score = 0
        self.add_new_tile()
        self.add_new_tile()

    def get_empty_cells(self):
        empty = []
        for i in range(SIZE):
            for j in range(SIZE):
                if self.grid[i][j] == 0:
                    empty.append((i, j))
        return empty

    def add_new_tile(self):
        empty = self.get_empty_cells()
        if not empty:
            return
        i, j = random.choice(empty)
        self.grid[i][j] = 2 if random.random() < 0.9 else 4

    def compress(self, row):
        new_row = [i for i in row if i != 0]
        new_row += [0] * (SIZE - len(new_row))
        return new_row

    def merge(self, row):
        for i in range(SIZE - 1):
            if row[i] != 0 and row[i] == row[i + 1]:
                row[i] *= 2
                self.score += row[i]
                row[i + 1] = 0
        return row

    def move_left(self):
        moved = False
        new_grid = []

        for row in self.grid:
            compressed = self.compress(row)
            merged = self.merge(compressed)
            final = self.compress(merged)
            new_grid.append(final)

            if final != row:
                moved = True

        self.grid = new_grid
        return moved

    def reverse(self):
        self.grid = [row[::-1] for row in self.grid]

    def transpose(self):
        self.grid = [list(row) for row in zip(*self.grid)]

    def move_right(self):
        self.reverse()
        moved = self.move_left()
        self.reverse()
        return moved

    def move_up(self):
        self.transpose()
        moved = self.move_left()
        self.transpose()
        return moved

    def move_down(self):
        self.transpose()
        moved = self.move_right()
        self.transpose()
        return moved

    def move(self, direction):
        if direction == "left":
            moved = self.move_left()
        elif direction == "right":
            moved = self.move_right()
        elif direction == "up":
            moved = self.move_up()
        elif direction == "down":
            moved = self.move_down()
        else:
            return False

        if moved:
            self.add_new_tile()

        return moved

    def can_move(self):
        # Si hay espacios vacíos
        if self.get_empty_cells():
            return True

        # Verificar posibles merges
        for i in range(SIZE):
            for j in range(SIZE):
                if j < SIZE - 1 and self.grid[i][j] == self.grid[i][j + 1]:
                    return True
                if i < SIZE - 1 and self.grid[i][j] == self.grid[i + 1][j]:
                    return True

        return False

    def is_game_over(self):
        return not self.can_move()

    def is_win(self):
        for row in self.grid:
            if 2048 in row:
                return True
        return False

    def clone(self):
        return copy.deepcopy(self)

    def print_board(self):
        for row in self.grid:
            print(row)
        print(f"Score: {self.score}")
        print("-" * 20)
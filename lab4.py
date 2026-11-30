from itertools import combinations, product

class Item:
    def __init__(self, name, sym, size, value):
        self.name, self.sym, self.size, self.value = name, sym, size, value

ITEMS = [
    Item("rifle", "r", 3, 25), Item("pistol", "p", 2, 15),
    Item("ammo", "a", 2, 15),  Item("medkit", "m", 2, 20),
    Item("inhaler", "i", 1, 5), Item("knife", "k", 1, 15),
    Item("axe", "x", 3, 20),   Item("talisman", "t", 1, 25),
    Item("flask", "f", 1, 15), Item("antidot", "d", 1, 10),
    Item("supplies", "s", 2, 20), Item("crossbow", "c", 2, 20),
]
ROWS, COLS = 2, 4
START = 10
MANDATORY = "d" #обязательный предмет


def can_place(grid, r, c, size, horizontal): #проверка возможности размещения предмета
    cells = [(r, c + k) if horizontal else (r + k, c) for k in range(size)] #список подходящих координат
    if all(0 <= y < ROWS and 0 <= x < COLS and grid[y][x] is None for y, x in cells):
        return cells
    return None


def pack(items, grid=None): #поиск раскладки
    if grid is None:
        grid = [[None] * COLS for _ in range(ROWS)]
        items = sorted(items, key=lambda it: -it.size)
    if not items:
        return grid
    it, rest = items[0], items[1:]
    for r, c, h in product(range(ROWS), range(COLS), (True, False)): #перебор ячеек и направлений
        cells = can_place(grid, r, c, it.size, h)
        if cells:
            for y, x in cells:
                grid[y][x] = it.sym
            res = pack(rest, grid)
            if res:
                return res
            for y, x in cells:
                grid[y][x] = None
    return None


def solve(): #выбор предметов
    capacity = ROWS * COLS
    total = sum(item.value for item in ITEMS)
    mandatory = next(item for item in ITEMS if item.sym == MANDATORY)
    optional = [item for item in ITEMS if item is not mandatory]
    best_items = []
    best_score = 0
    best_grid = None
    for count in range(len(optional) + 1):
        for subset in combinations(optional, count):
            chosen = list(subset) + [mandatory]
            if sum(item.size for item in chosen) > capacity:
                continue
            taken = sum(item.value for item in chosen)
            score = START + taken - (total - taken)
            if score <= best_score:
                continue
            grid = pack(chosen) #проверка на разложение предметов по сетке
            if grid is not None:
                best_items = chosen
                best_score = score
                best_grid = grid
    return best_items, best_score, best_grid


if __name__ == "__main__":
    chosen, score, grid = solve()
    if score <= 0 or grid is None:
        print("Решения нет")
    else:
        print("Взято:", ", ".join(it.name for it in chosen))
        print("Итоговые очки выживания:", score)
        for row in grid:
            print(",".join(f"[{c if c else ' '}]" for c in row))
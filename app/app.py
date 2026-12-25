import pygame
from board.board import Board
from board.state import State
from solvers.ai import get_marks
from collections import deque
from pathlib import Path

ICON_PATH = Path(__file__).parent / "icon.png"
TILE_SIZE = 32
TILE_DIR = Path(__file__).parent / "tiles"
DIFFICULTIES = {"Beginner": ((9, 9), 10), "Intermediate": ((16, 16), 40), "Expert": ((30, 16), 99)}
MOVE_DELAY = 1000
BUTTON_NAMES = ["Restart", *DIFFICULTIES]

def load_tiles():
    tiles = {}
    for path in TILE_DIR.glob("*.png"):
        if path.stem == "sprite_sheet":
            continue
        image = pygame.image.load(path).convert_alpha()
        tiles[path.stem] = pygame.transform.scale(image, (TILE_SIZE, TILE_SIZE))
    return tiles

def new_game(difficulty):
    size, mines = DIFFICULTIES[difficulty]
    return Board(*size, mines), State(*size), {}

def button_rects():
    return {name: pygame.Rect(20 + i * 170, 20, 160, 40)
            for i, name in enumerate(BUTTON_NAMES)}

def draw_buttons(screen, font, difficulty):
    for name, rect in button_rects().items():
        colour = "gold" if name == difficulty else "lightgray"
        pygame.draw.rect(screen, colour, rect)
        text = font.render(name, True, "black")
        screen.blit(text, text.get_rect(center=rect.center))

def tile_name(board, state, r, c, marks):
    if state[r][c] == 2:
        return "grey_flag"
    if state[r][c] == 0:
        return f"{marks.get((r, c), 'grey')}_hidden"
    if board.grid[r][c] == board.MINE:
        return "grey_mine_exploded"
    return f"grey_{board.grid[r][c]}"

def draw(screen, tiles, board, state, marks):
    offset_x = (screen.get_width() - board.col * TILE_SIZE) // 2
    offset_y = (screen.get_height() - board.row * TILE_SIZE) // 2

    for r in range(board.row):
        for c in range(board.col):
            name = tile_name(board, state, r, c, marks)
            x = offset_x + c * TILE_SIZE
            y = offset_y + r * TILE_SIZE
            screen.blit(tiles[name], (x, y))

pygame.init()

pygame.display.set_caption("Minesweeper")
icon = pygame.image.load(ICON_PATH)
pygame.display.set_icon(icon)

screen = pygame.display.set_mode((1280, 720), pygame.RESIZABLE)
clock = pygame.time.Clock()
running = True

difficulty = "Beginner"
board, state, marks = new_game(difficulty)

font = pygame.font.SysFont("arial", 24)

tiles = load_tiles()

moves = deque()
last_move_time = 0

while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.MOUSEBUTTONDOWN:
            clicked = next((name for name, rect in button_rects().items()
                            if rect.collidepoint(event.pos)), None)
            if clicked:
                if event.button == 1:
                    if clicked != "Restart":
                        difficulty = clicked
                    board, state, marks = new_game(difficulty)
                continue

            if board.is_terminal(state.visible_cells):
                continue
            offset_x = (screen.get_width() - board.col * TILE_SIZE) // 2
            offset_y = (screen.get_height() - board.row * TILE_SIZE) // 2
            mx, my = event.pos
            c = (mx - offset_x) // TILE_SIZE
            r = (my - offset_y) // TILE_SIZE
            if not (0 <= r < board.row and 0 <= c < board.col):
                continue
            cell = state.visible_cells[r][c]
            if event.button == 1 and cell == 0:
                state.visible_cells = board.result(state.visible_cells, (r, c))
                marks = {}
            elif event.button == 3 and cell != 1:
                state.visible_cells[r][c] = 0 if cell == 2 else 2
                marks = {}

        elif event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            if board.is_terminal(state.visible_cells):
                continue
            moves = [t for t, colour in marks.items() if colour != "red"]
            if not moves:
                marks = get_marks(board, state)
            else:
                for tile in moves:
                    if state.visible_cells[tile[0]][tile[1]] != 1:
                        state.visible_cells = board.result(state.visible_cells, tile)
                marks = {t: col for t, col in marks.items() if col == "red"}

    screen.fill("white")
    draw(screen, tiles, board, state.visible_cells, marks)
    draw_buttons(screen, font, difficulty)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
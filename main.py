
from nicegui import ui
import random

# =================================
# 1. GAME SETTINGS
# =================================

WIDTH = 20
HEIGHT = 20
CELL_SIZE = 25
GAME_SPEED = 0.15

# =================================
# 2. GAME DATA
# =================================

game = {
    'snake': [],
    'food': None,
    'direction': (1, 0),
    'next_direction': (1, 0),
    'score': 0,
    'running': False,
    'game_over': False,
}

cells = []

# =================================
# 3. INITIALIZE SNAKE
# =================================

def create_snake():
    x = WIDTH // 2
    y = HEIGHT // 2

    game['snake'] = [
        (x - i, y)
        for i in range(3)
    ]

    game['direction'] = (1, 0)
    game['next_direction'] = (1, 0)


# =================================
# 4. CREATE FOOD
# =================================

def create_food():
    available = [
        (x, y)
        for y in range(HEIGHT)
        for x in range(WIDTH)
        if (x, y) not in game['snake']
    ]

    if not available:
        game['running'] = False
        game['game_over'] = True
        status_label.text = '🏆 You Win!'
        return

    game['food'] = random.choice(available)


# =================================
# 5. CHANGE DIRECTION
# =================================

def change_direction(key):
    directions = {
        'ArrowUp': (0, -1),
        'ArrowDown': (0, 1),
        'ArrowLeft': (-1, 0),
        'ArrowRight': (1, 0),
        'w': (0, -1),
        's': (0, 1),
        'a': (-1, 0),
        'd': (1, 0),
    }

    new_direction = directions.get(key)

    if new_direction is None:
        return

    current = game['direction']

    # Prevent reverse movement
    if new_direction == (-current[0], -current[1]):
        return

    game['next_direction'] = new_direction


# =================================
# 6. MOVE SNAKE
# =================================

def move_snake():
    if not game['running']:
        return

    game['direction'] = game['next_direction']

    snake = game['snake']

    head_x, head_y = snake[0]
    dx, dy = game['direction']

    new_head = (head_x + dx, head_y + dy)

    # Check wall collision
    if not (
        0 <= new_head[0] < WIDTH
        and 0 <= new_head[1] < HEIGHT
    ):
        end_game()
        return

    eating = new_head == game['food']

    # Check body collision
    body = snake if eating else snake[:-1]

    if new_head in body:
        end_game()
        return

    # Move head
    snake.insert(0, new_head)

    if eating:
        game['score'] += 10
        create_food()
    else:
        snake.pop()


# =================================
# 7. GAME OVER
# =================================

def end_game():
    game['running'] = False
    game['game_over'] = True

    status_label.text = '💀 GAME OVER'
    status_label.classes(
        'text-red-500 font-bold text-xl'
    )

    timer.deactivate()


# =================================
# 8. RENDER GAME
# =================================

def render():
    snake = game['snake']
    food = game['food']

    for y in range(HEIGHT):
        for x in range(WIDTH):

            index = y * WIDTH + x
            cell = cells[index]
            position = (x, y)

            if position == snake[0]:
                color = '#00e676'

            elif position in snake:
                color = '#43a047'

            elif position == food:
                color = '#ff5252'

            else:
                color = '#263238'

            cell.style(
                f'background-color: {color};'
            )

    score_label.text = f'Score: {game["score"]}'


# =================================
# 9. GAME LOOP
# =================================

def game_loop():
    if not game['running']:
        return

    move_snake()

    render()


# =================================
# 10. RESTART GAME
# =================================

def start_game():
    game['score'] = 0
    game['game_over'] = False
    game['running'] = True

    create_snake()
    create_food()

    status_label.text = 'Game Running'
    status_label.classes(
        remove='text-red-500'
    )

    render()
    timer.activate()


# =================================
# 11. USER INTERFACE
# =================================

ui.page_title('Snake Game')

with ui.column().classes(
    'w-full items-center gap-4 p-4'
):

    ui.label('🐍 SNAKE GAME').classes(
        'text-4xl font-bold text-green-500'
    )

    score_label = ui.label('Score: 0').classes(
        'text-xl font-bold'
    )

    status_label = ui.label('Ready!').classes(
        'text-lg'
    )

    # Game board
    board = ui.element('div').style(
        f'''
        display: grid;
        grid-template-columns: repeat({WIDTH}, {CELL_SIZE}px);
        grid-template-rows: repeat({HEIGHT}, {CELL_SIZE}px);
        gap: 1px;
        padding: 5px;
        background: #111827;
        border: 3px solid #475569;
        border-radius: 10px;
        width: fit-content;
        max-width: 100%;
        overflow: auto;
        '''
    )

    # Create cells only once
    with board:
        for _ in range(WIDTH * HEIGHT):
            cell = ui.element('div').style(
                f'''
                width: {CELL_SIZE}px;
                height: {CELL_SIZE}px;
                background-color: #263238;
                border-radius: 3px;
                box-sizing: border-box;
                '''
            )

            cells.append(cell)

    ui.label(
        'Use Arrow Keys or WASD to move'
    ).classes('text-gray-500')

    ui.button(
        '🔄 Restart Game',
        on_click=start_game
    ).classes('bg-green-600 text-white px-8')


# =================================
# 12. KEYBOARD & TIMER
# =================================

ui.keyboard(
    on_key=lambda e: change_direction(e.key)
)

timer = ui.timer(
    GAME_SPEED,
    game_loop,
    active=False
)

# Start first game
start_game()

ui.run()

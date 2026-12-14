
from nicegui import ui
import random

# -------------------------
# Game Settings
# -------------------------

settings = {
    'width': 20,
    'height': 20,
    'cell_size': 25,
    'speed': 0.2,
    'initial_length': 3,
}

# -------------------------
# Game Data
# -------------------------

game = {
    'snake': [],
    'food': [],
    'direction': [1, 0],
    'score': 0,
    'running': True,
}

# -------------------------
# Initialize Game
# -------------------------

def create_snake():
    x = settings['width'] // 2
    y = settings['height'] // 2

    game['snake'] = [
        [x - i, y]
        for i in range(settings['initial_length'])
    ]


def create_food():
    while True:
        food = [
            random.randrange(settings['width']),
            random.randrange(settings['height'])
        ]

        if food not in game['snake']:
            game['food'] = food
            break


# -------------------------
# Movement
# -------------------------

def move_snake():
    if not game['running']:
        return

    snake = game['snake']

    head_x, head_y = snake[0]
    dx, dy = game['direction']

    new_head = [head_x + dx, head_y + dy]

    # Wall collision
    if not (
        0 <= new_head[0] < settings['width']
        and 0 <= new_head[1] < settings['height']
    ):
        game['running'] = False
        return

    # Self collision
    if new_head in snake:
        game['running'] = False
        return

    snake.insert(0, new_head)

    # Food collision
    if new_head == game['food']:
        game['score'] += 10
        create_food()
    else:
        snake.pop()


# -------------------------
# Keyboard Controls
# -------------------------

def change_direction(key):
    directions = {
        'ArrowUp': [0, -1],
        'ArrowDown': [0, 1],
        'ArrowLeft': [-1, 0],
        'ArrowRight': [1, 0],
    }

    new_direction = directions.get(key)

    if new_direction is None:
        return

    current = game['direction']

    # Prevent reverse movement
    if new_direction != [-current[0], -current[1]]:
        game['direction'] = new_direction


ui.keyboard(on_key=lambda e: change_direction(e.key))

# -------------------------
# Interface
# -------------------------

ui.page_title('Snake Game')

ui.label('🐍 Snake Game').classes('text-3xl font-bold')

score_label = ui.label('Score: 0')

board = ui.grid(
    columns=settings['width']
).classes('gap-0')

cells = []

for y in range(settings['height']):
    for x in range(settings['width']):
        cell = ui.element('div').style(
            f'width:{settings["cell_size"]}px;'
            f'height:{settings["cell_size"]}px;'
            'background:#263238;'
            'border:1px solid #37474f;'
        )
        cells.append(cell)


def render():
    snake = game['snake']
    food = game['food']

    for y in range(settings['height']):
        for x in range(settings['width']):
            index = y * settings['width'] + x
            cell = cells[index]

            if [x, y] == snake[0]:
                color = '#00e676'
            elif [x, y] in snake:
                color = '#43a047'
            elif [x, y] == food:
                color = '#ff5252'
            else:
                color = '#263238'

            cell.style(
                f'width:{settings["cell_size"]}px;'
                f'height:{settings["cell_size"]}px;'
                f'background:{color};'
                'border:1px solid #37474f;'
            )

    score_label.text = f'Score: {game["score"]}'


# -------------------------
# Game Loop
# -------------------------

create_snake()
create_food()
render()


def game_loop():
    move_snake()
    render()

    if not game['running']:
        timer.deactivate()
        ui.notify('Game Over!')


timer = ui.timer(settings['speed'], game_loop)

ui.run()


from nicegui import ui
import random


# ==========================================
# 1. GAME CONFIGURATION
# ==========================================

class Config:
    WIDTH = 20
    HEIGHT = 20
    CELL_SIZE = 24
    SPEED = 0.15
    INITIAL_LENGTH = 3


# ==========================================
# 2. GAME LOGIC
# ==========================================

class SnakeGame:

    def __init__(self):
        self.reset()

    def reset(self):
        x = Config.WIDTH // 2
        y = Config.HEIGHT // 2

        self.snake = [
            (x - i, y)
            for i in range(Config.INITIAL_LENGTH)
        ]

        self.direction = (1, 0)
        self.next_direction = (1, 0)

        self.score = 0
        self.running = True
        self.game_over = False
        self.won = False

        self.food = None
        self.create_food()

    def create_food(self):
        empty_cells = [
            (x, y)
            for y in range(Config.HEIGHT)
            for x in range(Config.WIDTH)
            if (x, y) not in self.snake
        ]

        if not empty_cells:
            self.running = False
            self.game_over = True
            self.won = True
            return

        self.food = random.choice(empty_cells)

    def change_direction(self, key):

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

        dx, dy = self.direction
        nx, ny = new_direction

        # Prevent reverse movement
        if (nx, ny) == (-dx, -dy):
            return

        self.next_direction = new_direction

    def move(self):

        if not self.running:
            return

        self.direction = self.next_direction

        head_x, head_y = self.snake[0]
        dx, dy = self.direction

        new_head = (
            head_x + dx,
            head_y + dy
        )

        # Wall collision
        if not (
            0 <= new_head[0] < Config.WIDTH
            and 0 <= new_head[1] < Config.HEIGHT
        ):
            self.end_game()
            return

        eating = new_head == self.food

        # The tail moves away unless food is eaten
        body = self.snake if eating else self.snake[:-1]

        # Body collision
        if new_head in body:
            self.end_game()
            return

        # Move snake
        self.snake.insert(0, new_head)

        if eating:
            self.score += 10
            self.create_food()
        else:
            self.snake.pop()

    def end_game(self):
        self.running = False
        self.game_over = True


# ==========================================
# 3. GAME INSTANCE
# ==========================================

game = SnakeGame()


# ==========================================
# 4. HTML BOARD RENDERER
# ==========================================

def render_board():

    snake = game.snake
    head = snake[0]

    html = f'''
    <div style="
        display: grid;
        grid-template-columns: repeat(
            {Config.WIDTH},
            {Config.CELL_SIZE}px
        );
        gap: 2px;
        padding: 8px;
        background: #111827;
        border: 2px solid #334155;
        border-radius: 12px;
        width: fit-content;
        max-width: 100%;
        box-sizing: border-box;
        overflow: auto;
    ">
    '''

    for y in range(Config.HEIGHT):
        for x in range(Config.WIDTH):

            position = (x, y)

            if position == head:
                color = '#a3e635'

            elif position in snake:
                color = '#4ade80'

            elif position == game.food:
                color = '#ef4444'

            else:
                color = '#263449'

            html += f'''
            <div style="
                width: {Config.CELL_SIZE}px;
                height: {Config.CELL_SIZE}px;
                background: {color};
                border-radius: 4px;
            "></div>
            '''

    html += '</div>'

    return html


# ==========================================
# 5. USER INTERFACE
# ==========================================

ui.page_title('Snake Game')

ui.query('body').style(
    'background-color: #0f172a;'
)

with ui.column().classes(
    'w-full items-center gap-4 p-4'
):

    ui.label('🐍 SNAKE GAME').classes(
        'text-4xl font-black text-lime-400'
    )

    score_label = ui.label(
        'Score: 0'
    ).classes(
        'text-2xl font-bold text-white'
    )

    status_label = ui.label(
        'Ready to play!'
    ).classes(
        'text-lg text-slate-300'
    )

    board = ui.html(
        render_board(),
        sanitize=False
    )

    ui.label(
        'Arrow Keys / WASD'
    ).classes(
        'text-slate-400'
    )

    with ui.row().classes('gap-3'):

        start_button = ui.button(
            'Start / Restart',
            on_click=lambda: restart_game()
        ).props('color=positive')

        pause_button = ui.button(
            'Pause',
            on_click=lambda: toggle_pause()
        ).props('color=warning')


# ==========================================
# 6. UI UPDATE
# ==========================================

def update_ui():

    board.set_content(render_board())

    score_label.text = f'Score: {game.score}'

    if game.won:
        status_label.text = '🏆 YOU WIN!'

    elif game.game_over:
        status_label.text = '💀 GAME OVER'

    elif not game.running:
        status_label.text = '⏸ PAUSED'

    else:
        status_label.text = '🟢 PLAYING'


# ==========================================
# 7. GAME CONTROLS
# ==========================================

def restart_game():

    game.reset()

    timer.activate()

    update_ui()


def toggle_pause():

    if game.game_over:
        return

    game.running = not game.running

    if game.running:
        timer.activate()
    else:
        timer.deactivate()

    update_ui()


def keyboard_handler(event):

    if not game.running:
        return

    game.change_direction(event.key)


ui.keyboard(on_key=keyboard_handler)


# ==========================================
# 8. GAME LOOP
# ==========================================

def game_loop():

    if not game.running:
        return

    game.move()

    update_ui()

    if game.game_over:
        timer.deactivate()


timer = ui.timer(
    Config.SPEED,
    game_loop,
    active=False
)


# ==========================================
# 9. INITIALIZE
# ==========================================

restart_game()

ui.run(title='Snake Game')

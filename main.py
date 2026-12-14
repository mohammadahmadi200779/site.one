
import time
from nicegui import ui

messages = []
last_sent = {}
MAX_MESSAGES = 200
MAX_LENGTH = 2000

@ui.page('/')
def home():
    ui.label('📩 پیام ناشناس').classes('text-3xl font-bold')
    ui.label('هرچی دوست داری بنویس و بفرست ❤️')

    message = ui.textarea(
        label='متن پیام',
        placeholder='اینجا بنویس...'
    ).classes('w-full').props('maxlength=2000')

    def send():
        text = (message.value or '').strip()

        if not text:
            ui.notify('پیامت خالیه!', type='warning')
            return

        if len(text) > MAX_LENGTH:
            ui.notify('پیام خیلی طولانیه!', type='negative')
            return

        messages.append({
            'text': text,
            'time': time.strftime('%H:%M:%S')
        })

        if len(messages) > MAX_MESSAGES:
            messages.pop(0)

        message.value = ''
        ui.notify('پیامت ارسال شد ❤️', type='positive')

    ui.button('ارسال پیام ✉️', on_click=send).classes('w-full')

@ui.page('/inbox')
def inbox():
    ui.label('📬 پیام‌های دریافتی').classes('text-3xl font-bold')

    container = ui.column().classes('w-full')

    def refresh():
        container.clear()
        with container:
            if not messages:
                ui.label('هنوز پیامی دریافت نشده.')
            for item in reversed(messages):
                with ui.card().classes('w-full'):
                    ui.label(item['text']).classes('whitespace-pre-wrap')
                    ui.label(item['time']).classes('text-gray-500 text-xs')

    ui.button('به‌روزرسانی پیام‌ها', on_click=refresh)
    refresh()

ui.run(host='0.0.0.0', port=8080)

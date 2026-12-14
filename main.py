
import os
import time
from nicegui import ui, app

# رمز ورود به صندوق پیام را از متغیر محیطی می‌خوانیم
ADMIN_PASSWORD = os.getenv('ADMIN_PASSWORD', '')
STORAGE_SECRET = os.getenv('STORAGE_SECRET', '')

if not ADMIN_PASSWORD or not STORAGE_SECRET:
    raise RuntimeError(
        'Please set ADMIN_PASSWORD and STORAGE_SECRET environment variables.'
    )

# پیام‌ها فقط در RAM هستند و در فایل یا دیتابیس ذخیره نمی‌شوند
messages = []
MAX_MESSAGES = 100
MAX_LENGTH = 1000
COOLDOWN = 10


@ui.page('/')
def public_page():
    ui.label('📩 پیام ناشناس').classes('text-3xl font-bold')
    ui.label('حرفی داری؟ ناشناس برام پیام بفرست.')
    ui.separator()

    message = ui.textarea(
        label='پیامت را بنویس',
        placeholder='پیامت اینجا نوشته می‌شود...'
    ).classes('w-full').props('maxlength=1000')

    counter = ui.label('حداکثر ۱۰۰۰ کاراکتر').classes('text-gray-500')

    def send_message():
        text = (message.value or '').strip()

        if not text:
            ui.notify('اول یک پیام بنویس!', type='warning')
            return

        if len(text) > MAX_LENGTH:
            ui.notify('پیامت بیش از حد طولانی است.', type='negative')
            return

        # محدودیت موقت برای هر نشست مرورگر
        now = time.monotonic()
        last_sent = app.storage.user.get('last_sent', 0)

        if now - last_sent < COOLDOWN:
            ui.notify('برای ارسال پیام بعدی کمی صبر کن.', type='warning')
            return

        messages.append(text)

        if len(messages) > MAX_MESSAGES:
            del messages[0]

        app.storage.user['last_sent'] = now
        message.value = ''
        ui.notify('پیامت با موفقیت ارسال شد ❤️', type='positive')

    message.on('input', lambda e: counter.set_text(
        f'{len(e.args or "")} / {MAX_LENGTH}'
    ))

    ui.button('ارسال ناشناس ✉️', on_click=send_message).classes(
        'w-full'
    ).props('color=primary')

    ui.label('🔒 برای ارسال پیام نیازی به ثبت‌نام نیست.').classes(
        'text-sm text-gray-500 mt-4'
    )


@ui.page('/inbox')
def inbox_page():
    ui.label('🔐 صندوق پیام‌های من').classes('text-3xl font-bold')

    def show_inbox():
        ui.separator()
        ui.label(f'تعداد پیام‌ها: {len(messages)}').classes(
            'text-lg font-bold'
        )

        for index, text in enumerate(messages):
            with ui.card().classes('w-full'):
                ui.label(f'پیام {index + 1}').classes('font-bold')
                ui.label(text).classes('whitespace-pre-wrap')

        def clear_messages():
            messages.clear()
            ui.notify('همه پیام‌ها پاک شدند.')
            ui.navigate.to('/inbox')

        ui.button(
            'پاک‌کردن همه پیام‌ها',
            on_click=clear_messages
        ).props('color=negative')

    if app.storage.user.get('is_admin'):
        show_inbox()
        return

    password = ui.input(
        'رمز ورود',
        password=True,
        password_toggle_button=True
    ).classes('w-full')

    def login():
        if password.value == ADMIN_PASSWORD:
            app.storage.user['is_admin'] = True
            ui.navigate.to('/inbox')
        else:
            ui.notify('رمز عبور اشتباه است.', type='negative')

    ui.button('ورود به صندوق پیام', on_click=login).classes('w-full')


ui.run(
    host='0.0.0.0',
    port=8080,
    storage_secret=STORAGE_SECRET
)

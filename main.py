
from nicegui import ui, app
from datetime import datetime
import os

# ---------------- SETTINGS ----------------

INBOX_PASSWORD = '3243415411'
STORAGE_SECRET = os.getenv(
    'STORAGE_SECRET',
    'change-this-to-a-long-random-secret-2026'
)

MAX_MESSAGES = 200
MAX_LENGTH = 2000

# پیام‌ها فقط در حافظه موقت
messages = []
next_id = 1

# ---------------- DESIGN ----------------

ui.add_head_html("""
<meta name="viewport" content="width=device-width, initial-scale=1">

<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Vazirmatn:wght@300;400;500;600;700;800;900&display=swap" rel="stylesheet">

<style>
* {
    font-family: 'Vazirmatn', sans-serif !important;
    box-sizing: border-box;
}

body {
    background: #080713;
    color: #fff;
    margin: 0;
}

.q-page {
    min-height: 100vh;
}

.bg-main {
    background:
        radial-gradient(ellipse at 10% 10%, #5424a855, transparent 40%),
        radial-gradient(ellipse at 90% 80%, #a326b344, transparent 40%),
        #080713;
}

.glass {
    background: rgba(255,255,255,.055);
    border: 1px solid rgba(255,255,255,.12);
    backdrop-filter: blur(20px);
    border-radius: 26px;
    box-shadow: 0 15px 60px #0005;
}

.hero-title {
    background: linear-gradient(90deg,#fff,#d5a5ff,#9e72ff);
    -webkit-background-clip: text;
    color: transparent;
    font-weight: 900;
    letter-spacing: -1px;
}

.glow-button {
    background: linear-gradient(110deg,#8b45ff,#c13cff) !important;
    color: white !important;
    border-radius: 15px !important;
    box-shadow: 0 8px 30px #9a36ff55 !important;
    transition: .25s ease !important;
    font-weight: 800 !important;
}

.glow-button:hover {
    transform: translateY(-3px);
    box-shadow: 0 12px 38px #a33cff88 !important;
}

.q-field__control {
    background: rgba(255,255,255,.055) !important;
    border-radius: 16px !important;
}

.q-field__native, .q-field__label {
    color: white !important;
}

.q-field--outlined .q-field__control:before {
    border-color: #ffffff25 !important;
}

.q-field--outlined .q-field__control:hover:before {
    border-color: #a76bff !important;
}

.message-card {
    background: linear-gradient(135deg,#211638,#171326);
    border: 1px solid #ffffff15;
    border-radius: 19px;
    padding: 18px;
    width: 100%;
    overflow-wrap: anywhere;
}

.small-muted {
    color: #a8a0bb;
}

.pill {
    background: #a04aff22;
    color: #d7b4ff;
    border: 1px solid #a04aff55;
    padding: 6px 12px;
    border-radius: 30px;
    font-size: 12px;
}

.footer {
    color: #817990;
    font-size: 12px;
}

</style>
""")


def page_background():
    ui.query('body').classes('bg-main')


# ---------------- HOME PAGE ----------------

@ui.page('/')
def home():
    page_background()

    with ui.column().classes(
        'w-full max-w-2xl mx-auto px-4 py-10 items-center'
    ):

        with ui.row().classes('items-center gap-2 mb-10'):
            ui.label('✦').classes('text-3xl text-purple-400')
            ui.label('SECRET DROP').classes(
                'text-xl font-black tracking-widest'
            )

        with ui.column().classes('items-center text-center gap-3 mb-8'):
            ui.label('💌').classes('text-6xl')
            ui.label('حرفی داری؟').classes(
                'hero-title text-5xl text-center'
            )
            ui.label('اینجا می‌تونی هرچی تو دلت هست بگی...').classes(
                'text-lg text-purple-200'
            )
            ui.label('بدون اسم، بدون ثبت‌نام، بدون خجالت').classes(
                'small-muted text-sm'
            )

        with ui.card().classes('glass w-full p-5 md:p-8'):
            ui.label('✍️ پیام خودتو بنویس').classes(
                'text-xl font-bold mb-1'
            )

            ui.label('هر حرفی داری، راحت بگو.').classes(
                'small-muted text-sm mb-4'
            )

            message_input = ui.textarea(
                placeholder='از اینجا شروع کن... ❤️'
            ).props(
                'outlined autogrow maxlength=2000'
            ).classes('w-full')

            counter = ui.label('۰ از ۲۰۰۰ کاراکتر').classes(
                'small-muted text-xs'
            )

            message_input.on(
                'update:model-value',
                lambda e: counter.set_text(
                    f'{len(e.args or "")} از ۲۰۰۰ کاراکتر'
                )
            )

            ui.separator().classes('my-4 opacity-20')

            def send_message():
                global next_id

                text = (message_input.value or '').strip()

                if not text:
                    ui.notify(
                        'اول یه چیزی بنویس 😊',
                        type='warning'
                    )
                    return

                if len(text) > MAX_LENGTH:
                    ui.notify(
                        'پیامت بیش از حد طولانیه!',
                        type='negative'
                    )
                    return

                messages.append({
                    'id': next_id,
                    'text': text,
                    'time': datetime.now().strftime(
                        '%Y/%m/%d - %H:%M'
                    )
                })

                next_id += 1

                if len(messages) > MAX_MESSAGES:
                    messages.pop(0)

                message_input.value = ''
                counter.set_text('۰ از ۲۰۰۰ کاراکتر')

                ui.notify(
                    'پیامت با موفقیت ارسال شد ❤️',
                    type='positive'
                )

                success_label.set_visibility(True)

            ui.button(
                'ارسال پیام ناشناس  ✨',
                on_click=send_message
            ).classes('glow-button w-full py-3 text-lg')

            success_label = ui.label(
                '✓ پیام تو با موفقیت ثبت شد!'
            ).classes(
                'text-green-400 text-center mt-4'
            )
            success_label.set_visibility(False)

        with ui.column().classes('items-center mt-8 gap-2'):
            ui.label('🔒 هویت فرستنده در برنامه ثبت نمی‌شود').classes(
                'small-muted text-xs'
            )
            ui.label('ساخته شده با ❤️').classes('footer')


# ---------------- INBOX PAGE ----------------

@ui.page('/inbox')
def inbox():
    page_background()

    with ui.column().classes(
        'w-full max-w-3xl mx-auto px-4 py-10'
    ):

        with ui.row().classes(
            'w-full justify-between items-center mb-8'
        ):
            with ui.row().classes('items-center gap-2'):
                ui.label('📬').classes('text-3xl')
                ui.label('SECRET INBOX').classes(
                    'text-xl font-black'
                )

            ui.button(
                'صفحه اصلی',
                on_click=lambda: ui.navigate.to('/')
            ).props('flat color=white')

        # Authentication

        if not app.storage.user.get('admin_logged_in', False):

            with ui.card().classes(
                'glass w-full max-w-md mx-auto p-6 md:p-8'
            ):
                ui.label('🔐').classes(
                    'text-5xl text-center w-full'
                )

                ui.label('ورود به صندوق پیام').classes(
                    'text-2xl font-black text-center w-full mt-3'
                )

                ui.label('این بخش مخصوص صاحب صندوق است.').classes(
                    'small-muted text-center w-full mb-5'
                )

                password = ui.input(
                    'رمز عبور',
                    password=True,
                    password_toggle_button=True
                ).props('outlined').classes('w-full')

                def login():
                    if password.value == INBOX_PASSWORD:
                        app.storage.user['admin_logged_in'] = True
                        ui.navigate.to('/inbox')
                    else:
                        ui.notify(
                            'رمز عبور اشتباه است!',
                            type='negative'
                        )

                password.on('keydown.enter', login)

                ui.button(
                    'ورود به اینباکس',
                    on_click=login
                ).classes('glow-button w-full py-3')

            return

        # Authenticated inbox

        with ui.row().classes(
            'w-full items-center justify-between mb-4'
        ):
            with ui.column().classes('gap-0'):
                ui.label('پیام‌های دریافتی').classes(
                    'text-2xl font-black'
                )
                ui.label('پیام‌های ناشناس تو اینجا هستند').classes(
                    'small-muted text-sm'
                )

            ui.button(
                'خروج',
                on_click=lambda: logout()
            ).props('flat color=red')

        stats = ui.card().classes(
            'glass w-full p-5 mb-5'
        )

        message_container = ui.column().classes(
            'w-full gap-3'
        )

        def logout():
            app.storage.user['admin_logged_in'] = False
            ui.navigate.to('/inbox')

        def refresh():
            message_container.clear()

            with stats:
                stats.clear()
                with stats:
                    with ui.row().classes(
                        'items-center justify-between w-full'
                    ):
                        with ui.column().classes('gap-0'):
                            ui.label('تعداد پیام‌ها').classes(
                                'small-muted text-sm'
                            )
                            ui.label(str(len(messages))).classes(
                                'text-4xl font-black text-purple-300'
                            )
                        ui.label('💌').classes('text-4xl')

            with message_container:
                if not messages:
                    with ui.card().classes(
                        'glass w-full p-10 items-center'
                    ):
                        ui.label('📭').classes('text-5xl')
                        ui.label('هنوز پیامی نداری').classes(
                            'text-xl font-bold'
                        )
                        ui.label(
                            'وقتی کسی پیام بفرسته، اینجا می‌بینیش.'
                        ).classes('small-muted text-center')
                    return

                for item in reversed(messages):
                    with ui.card().classes('message-card'):
                        with ui.row().classes(
                            'w-full justify-between items-center'
                        ):
                            ui.label('✉️ پیام ناشناس').classes(
                                'text-sm font-bold text-purple-300'
                            )
                            ui.label(item['time']).classes(
                                'text-xs small-muted'
                            )

                        ui.label(item['text']).classes(
                            'text-base whitespace-pre-wrap mt-3'
                        )

                        def delete_one(message_id=item['id']):
                            messages[:] = [
                                m for m in messages
                                if m['id'] != message_id
                            ]
                            refresh()
                            ui.notify('پیام حذف شد.')

                        ui.button(
                            'حذف پیام',
                            on_click=delete_one
                        ).props('flat color=red size=sm')

        with ui.row().classes('w-full gap-2 mb-5'):
            ui.button(
                '🔄 بروزرسانی',
                on_click=refresh
            ).classes('glow-button')

            def clear_all():
                messages.clear()
                refresh()
                ui.notify('همه پیام‌ها پاک شدند.')

            ui.button(
                '🗑 پاک‌کردن همه',
                on_click=lambda: ui.dialog()
            ).props('outline color=red').on(
                'click',
                lambda: confirm_dialog.open()
            )

        confirm_dialog = ui.dialog()
        with confirm_dialog, ui.card().classes('glass p-5'):
            ui.label('از حذف همه پیام‌ها مطمئنی؟').classes(
                'text-lg font-bold'
            )
            with ui.row().classes('justify-end w-full'):
                ui.button(
                    'لغو',
                    on_click=confirm_dialog.close
                ).props('flat')
                ui.button(
                    'بله، حذف کن',
                    on_click=lambda: (
                        clear_all(),
                        confirm_dialog.close()
                    )
                ).props('color=negative')

        refresh()


# ---------------- RUN ----------------

ui.run(
    host='0.0.0.0',
    port=8080,
    title='SECRET DROP',
    favicon='💌',
    storage_secret=STORAGE_SECRET,
    reload=False
)

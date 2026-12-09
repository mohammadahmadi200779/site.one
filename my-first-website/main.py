
from nicegui import ui

# تنظیمات ظاهری
ui.dark_mode().enable()
ui.query('body').style('background-color: #080808; direction: rtl;')

# -------------------------
# Header
# -------------------------

with ui.row().classes(
    'w-full items-center justify-between px-6 md:px-12 py-6 '
    'border-b border-gray-800'
):
    ui.label('MOHAMMAD.').classes(
        'text-2xl font-black tracking-widest text-white'
    )

    with ui.row().classes('items-center gap-5'):
        ui.link('خانه', '#home').classes('text-gray-300 no-underline')
        ui.link('درباره من', '#about').classes('text-gray-300 no-underline')
        ui.link('پروژه‌ها', '#projects').classes('text-gray-300 no-underline')
        ui.link('تماس', '#contact').classes('text-gray-300 no-underline')


# -------------------------
# Hero Section
# -------------------------

with ui.column().classes(
    'w-full max-w-6xl mx-auto px-6 py-24 gap-8'
).props('id=home'):

    ui.label('سلام، خوش اومدی 👋').classes(
        'text-lg text-gray-400'
    )

    ui.label('من محمد هستم.').classes(
        'text-5xl md:text-7xl font-black text-white'
    )

    ui.label('طراح و توسعه‌دهنده وب').classes(
        'text-2xl md:text-3xl text-gray-400 font-bold'
    )

    ui.label(
        'من با استفاده از Python و تکنولوژی‌های مدرن، '
        'تجربه‌های دیجیتال ساده، زیبا و کاربردی خلق می‌کنم.'
    ).classes(
        'text-lg text-gray-400 max-w-2xl leading-9'
    )

    with ui.row().classes('gap-4 mt-4 flex-wrap'):
        ui.link('مشاهده پروژه‌ها ↓', '#projects').classes(
            'bg-white text-black px-7 py-3 rounded-lg '
            'font-bold no-underline'
        )

        ui.link('ارتباط با من', '#contact').classes(
            'border border-gray-600 text-white px-7 py-3 '
            'rounded-lg no-underline'
        )


# -------------------------
# About Section
# -------------------------

with ui.column().classes(
    'w-full max-w-6xl mx-auto px-6 py-16 gap-5'
).props('id=about'):

    ui.label('01 / ABOUT ME').classes(
        'text-sm tracking-widest text-gray-500'
    )

    ui.label('درباره من').classes(
        'text-4xl font-bold text-white'
    )

    ui.label(
        'من به دنیای برنامه‌نویسی و طراحی علاقه دارم. '
        'تمرکز من روی ساخت وب‌سایت‌هایی است که علاوه بر زیبایی، '
        'سریع، کاربردی و قابل توسعه باشند.'
    ).classes(
        'text-gray-400 text-lg leading-9 max-w-3xl'
    )


# -------------------------
# Projects Section
# -------------------------

with ui.column().classes(
    'w-full max-w-6xl mx-auto px-6 py-16 gap-8'
).props('id=projects'):

    ui.label('02 / SELECTED WORK').classes(
        'text-sm tracking-widest text-gray-500'
    )

    ui.label('پروژه‌های من').classes(
        'text-4xl font-bold text-white'
    )

    with ui.grid(columns=1).classes('w-full md:grid-cols-3 gap-5'):

        projects = [
            ('01', 'وب‌سایت شخصی',
             'یک وب‌سایت مدرن برای معرفی مهارت‌ها و نمونه‌کارها.',
             ['Python', 'NiceGUI']),

            ('02', 'داشبورد مدیریتی',
             'پنل مدیریت برای نمایش اطلاعات و آمار.',
             ['Python', 'Dashboard']),

            ('03', 'ابزار هوشمند',
             'یک ابزار کاربردی مبتنی بر هوش مصنوعی.',
             ['Python', 'AI']),
        ]

        for number, title, description, tags in projects:
            with ui.card().classes(
                'w-full bg-gray-900 border border-gray-800 '
                'rounded-2xl p-5'
            ):
                ui.label(number).classes(
                    'text-gray-500 text-sm'
                )

                ui.label(title).classes(
                    'text-2xl font-bold text-white mt-4'
                )

                ui.label(description).classes(
                    'text-gray-400 leading-8 mt-2'
                )

                with ui.row().classes('gap-2 mt-4 flex-wrap'):
                    for tag in tags:
                        ui.label(tag).classes(
                            'text-xs text-white bg-gray-800 '
                            'rounded-full px-3 py-2'
                        )


# -------------------------
# Contact Section
# -------------------------

with ui.column().classes(
    'w-full max-w-6xl mx-auto px-6 py-20 gap-5'
).props('id=contact'):

    ui.label('03 / CONTACT').classes(
        'text-sm tracking-widest text-gray-500'
    )

    ui.label('بیایید همکاری کنیم!').classes(
        'text-4xl md:text-5xl font-black text-white'
    )

    ui.label(
        'برای همکاری، پیشنهاد پروژه یا ارتباط با من پیام بده.'
    ).classes('text-gray-400 text-lg')

    ui.link(
        'ارسال ایمیل ↗',
        'mailto:hello@example.com'
    ).classes(
        'text-white border border-gray-600 rounded-lg '
        'px-7 py-3 no-underline w-fit mt-4'
    )


# -------------------------
# Footer
# -------------------------

with ui.column().classes(
    'w-full items-center py-8 border-t border-gray-800'
):
    ui.label('© 2026 Mohammad. All rights reserved.').classes(
        'text-gray-500 text-sm text-center'
    )


# -------------------------
# Run Application
# -------------------------

ui.run(
    host='0.0.0.0',
    port=8080,
    title='Mohammad | Portfolio'
)

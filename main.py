from nicegui import ui

ui.page_title('نُوا | فضای کار هوشمند')
ui.add_head_html(r'''
<style>
@import url('https://fonts.googleapis.com/css2?family=Vazirmatn:wght@300;400;500;600;700;800&display=swap');
:root { --ink:#17233c; --muted:#75819a; --purple:#6c63ff; --line:#edf0f6; }
* { font-family:'Vazirmatn',sans-serif !important; }
body { background:#f6f7fb; color:var(--ink); }
.q-page { direction:rtl; }
.shell { max-width:1250px; margin:auto; padding:24px; }
.topbar { background:rgba(255,255,255,.9); border:1px solid #eef0f6; border-radius:20px; padding:12px 18px; box-shadow:0 8px 30px rgba(32,45,80,.04); }
.brand-mark { width:42px;height:42px;border-radius:14px;background:linear-gradient(135deg,#7168ff,#a79cff);display:flex;align-items:center;justify-content:center;color:white;font-size:22px;font-weight:800; }
.hero { background:linear-gradient(115deg,#222b50,#393b78 56%,#7168d9); color:white; border-radius:28px; padding:34px; overflow:hidden; }
.hero-pill { display:inline-block;background:#ffffff1c;border:1px solid #ffffff30;padding:6px 12px;border-radius:30px;font-size:12px; }
.stat-card,.panel { background:white;border:1px solid var(--line);border-radius:22px;box-shadow:0 8px 28px rgba(32,45,80,.035); }
.stat-card { padding:20px; min-height:130px; }
.stat-icon { width:42px;height:42px;border-radius:14px;display:flex;align-items:center;justify-content:center;font-size:20px; }
.muted { color:var(--muted); }
.task-row { padding:13px 0;border-bottom:1px solid #f0f2f7; }
.progress-track { height:8px;background:#eef0f7;border-radius:20px;overflow:hidden; }
.progress-fill { height:100%;border-radius:20px;background:linear-gradient(90deg,#6c63ff,#9d8cff); }
.soft-btn { border-radius:12px !important; }
.q-btn { letter-spacing:0 !important; }
@media(max-width:700px){ .shell{padding:12px}.hero{padding:24px}.hero-title{font-size:26px !important} }
</style>
''')

def new_project():
    with ui.dialog() as dialog, ui.card().classes('p-5 w-80'):
        ui.label('ساخت پروژه جدید').classes('text-lg font-bold')
        name = ui.input('نام پروژه').classes('w-full')
        def save():
            if name.value.strip():
                ui.notify(f'پروژه «{name.value}» ایجاد شد.')
                dialog.close()
            else:
                ui.notify('لطفاً نام پروژه را وارد کن.', type='warning')
        ui.button('ایجاد پروژه', on_click=save).props('unelevated color=deep-purple').classes('w-full')
    dialog.open()

with ui.column().classes('shell w-full gap-6'):
    with ui.row().classes('topbar w-full items-center justify-between no-wrap'):
        with ui.row().classes('items-center gap-3'):
            ui.html('<div class="brand-mark">ن</div>')
            with ui.column().classes('gap-0'):
                ui.label('نُوا').classes('text-xl font-extrabold')
                ui.label('فضای کار هوشمند').classes('text-xs muted')
        with ui.row().classes('items-center gap-2'):
            ui.button('راهنما', icon='help_outline', on_click=lambda: ui.notify('به نُوا خوش آمدید!')).props('flat color=grey-7').classes('soft-btn')
            ui.button('اعلان‌ها', icon='notifications_none', on_click=lambda: ui.notify('فعلاً اعلان تازه‌ای ندارید.')).props('flat color=grey-7').classes('soft-btn')
            ui.avatar('م', color='deep-purple-2', text_color='deep-purple-10')

    with ui.row().classes('hero w-full items-center justify-between'):
        with ui.column().classes('gap-3').style('z-index:1;max-width:650px'):
            ui.html('<span class="hero-pill">✦ پنل مدیریت شخصی شما</span>')
            ui.label('ایده‌هایت را به نتیجه تبدیل کن.').classes('text-4xl font-extrabold leading-tight')
            ui.label('همه کارها، برنامه‌ها و پیشرفت‌هایت را در یک فضای ساده و زیبا مدیریت کن.').classes('text-base').style('color:#e0e2ff;max-width:540px')
            with ui.row().classes('gap-2 mt-2'):
                ui.button('شروع یک پروژه جدید', icon='add', on_click=new_project).props('unelevated color=white text-color=deep-purple-9').classes('soft-btn px-3')
                ui.button('مشاهده گزارش‌ها', icon='arrow_back', on_click=lambda: ui.notify('بخش گزارش‌ها به‌زودی در دسترس است.')).props('outline color=white').classes('soft-btn')
        with ui.column().classes('items-center').style('z-index:1;min-width:160px'):
            ui.html('<div style="width:145px;height:145px;border-radius:38px;background:#ffffff17;border:1px solid #ffffff35;display:flex;align-items:center;justify-content:center;font-size:68px">✧</div>')
            ui.label('امروز، روز ساختن است').classes('text-sm mt-2').style('color:#e0e2ff')

    with ui.grid(columns=4).classes('w-full gap-4'):
        stats = [
            ('پروژه‌های فعال','۱۲','📁','#eeeaff','#685cff'),
            ('وظایف انجام‌شده','۸۴','✓','#e3f8ef','#159b69'),
            ('ساعت تمرکز','۲۶.۵','◷','#fff2df','#dc9130'),
            ('همکاری‌ها','۰۸','♧','#e7f2ff','#4389d7'),
        ]
        for title, value, icon, bg, fg in stats:
            with ui.column().classes('stat-card gap-2'):
                with ui.row().classes('w-full items-center justify-between'):
                    ui.label(title).classes('text-sm muted')
                    ui.html(f'<div class="stat-icon" style="background:{bg};color:{fg}">{icon}</div>')
                ui.label(value).classes('text-3xl font-extrabold')
                ui.label('↑ ۱۲٪ نسبت به ماه قبل').classes('text-xs').style('color:#159b69')

    with ui.grid(columns=2).classes('w-full gap-4'):
        with ui.column().classes('panel p-5 gap-4'):
            with ui.row().classes('w-full items-center justify-between'):
                ui.label('پروژه‌های اخیر').classes('text-lg font-bold')
                ui.button('همه پروژه‌ها', on_click=lambda: ui.notify('نمایش همه پروژه‌ها')).props('flat color=deep-purple')
            projects = [
                ('طراحی وب‌سایت نُوا',72,'#7168ff'),
                ('هویت بصری برند',48,'#19a879'),
                ('استراتژی محتوا',25,'#e5a13c'),
            ]
            for name, percent, color in projects:
                with ui.column().classes('w-full gap-2'):
                    with ui.row().classes('w-full items-center justify-between'):
                        ui.label(name).classes('font-semibold')
                        ui.label(f'{percent}٪').classes('text-sm muted')
                    ui.html(f'<div class="progress-track"><div class="progress-fill" style="width:{percent}%;background:{color}"></div></div>')

        with ui.column().classes('panel p-5 gap-3'):
            with ui.row().classes('w-full items-center justify-between'):
                ui.label('کارهای امروز').classes('text-lg font-bold')
                ui.badge('۳ مورد').props('color=deep-purple-1 text-color=deep-purple')
            task_area = ui.column().classes('w-full gap-0')
            def add_task_row(task_text):
                with task_area:
                    with ui.row().classes('task-row w-full items-center justify-between'):
                        ui.checkbox(task_text).props('dense')
                        ui.label('امروز').classes('text-xs muted')
            for task in ['بررسی طرح اولیه صفحه اصلی','جلسه هماهنگی تیم محصول','ارسال نسخه نهایی محتوا']:
                add_task_row(task)
            with ui.row().classes('w-full items-center gap-2 mt-1'):
                task_input = ui.input(placeholder='یک کار جدید بنویس...').props('outlined dense').classes('flex-1')
                def add_task():
                    value = task_input.value.strip()
                    if value:
                        add_task_row(value)
                        task_input.value = ''
                        ui.notify('کار جدید اضافه شد.')
                ui.button(icon='add', on_click=add_task).props('unelevated color=deep-purple').classes('soft-btn')

    with ui.row().classes('panel w-full p-5 items-center justify-between'):
        with ui.column().classes('gap-1'):
            ui.label('آماده‌ای یک قدم جلوتر بروی؟').classes('font-bold text-lg')
            ui.label('یک هدف کوچک برای امروز انتخاب کن و شروع کن.').classes('muted text-sm')
        ui.button('ثبت هدف امروز', icon='flag', on_click=lambda: ui.notify('عالیه! هدفت را انتخاب کن و شروع کن.')).props('unelevated color=deep-purple').classes('soft-btn')

ui.run(host='0.0.0.0', port=8080, title='نُوا', reload=False)

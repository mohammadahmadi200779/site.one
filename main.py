
from nicegui import ui

ui.page_title("محمد احمدی | پروفایل شخصی")
ui.colors(primary="#a78bfa", secondary="#8b5cf6")

ui.add_head_html("""
<meta name="viewport" content="width=device-width, initial-scale=1">

<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Vazirmatn:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">

<style>
* {
    font-family: 'Vazirmatn', sans-serif !important;
    box-sizing: border-box;
}

body {
    margin: 0;
    color: #fff;
    background:
        radial-gradient(circle at 15% 15%, #39275e 0, transparent 35%),
        radial-gradient(circle at 85% 85%, #193c55 0, transparent 35%),
        #0b1020;
}

.profile-card {
    width: 100%;
    max-width: 470px;
    background: rgba(255,255,255,.055);
    border: 1px solid rgba(255,255,255,.12);
    backdrop-filter: blur(25px);
    border-radius: 30px;
    padding: 38px 28px;
    box-shadow: 0 25px 80px rgba(0,0,0,.4);
}

.avatar {
    width: 115px;
    height: 115px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 55px;
    background: linear-gradient(135deg,#a78bfa,#6366f1);
    border: 4px solid rgba(255,255,255,.2);
    box-shadow: 0 0 35px rgba(167,139,250,.35);
}

.glow {
    color: #c4b5fd;
    text-shadow: 0 0 20px rgba(167,139,250,.5);
}

.social-link {
    width: 100%;
    padding: 15px 20px;
    border-radius: 16px;
    background: rgba(255,255,255,.07);
    border: 1px solid rgba(255,255,255,.1);
    color: white;
    transition: .25s;
    text-decoration: none;
    display: flex;
    justify-content: space-between;
    align-items: center;
}

.social-link:hover {
    background: rgba(139,92,246,.2);
    border-color: #a78bfa;
    transform: translateY(-3px);
}

.muted {
    color: #9ca3af;
}

.tag {
    background: rgba(167,139,250,.12);
    border: 1px solid rgba(167,139,250,.2);
    color: #c4b5fd;
    padding: 7px 13px;
    border-radius: 30px;
    font-size: 12px;
}

@media(max-width:480px) {
    .profile-card {
        padding: 30px 20px;
    }
}
</style>
""")

with ui.column().classes(
    "w-full min-h-screen items-center justify-center"
).style("padding:25px;direction:rtl"):

    with ui.column().classes("profile-card items-center gap-5"):

        # Profile
        ui.html('<div class="avatar">👨🏻‍💻</div>')

        ui.label("محمد احمدی").classes(
            "text-3xl font-black glow"
        )

        ui.label(
            "برنامه‌نویس Python و توسعه‌دهنده وب"
        ).classes("text-center text-base font-semibold")

        ui.label(
            "علاقه‌مند به ساخت محصولات دیجیتال، "
            "برنامه‌نویسی و تکنولوژی."
        ).classes(
            "muted text-center text-sm"
        ).style("line-height:2.2")

        with ui.row().classes("justify-center gap-2"):
            ui.label("Python").classes("tag")
            ui.label("NiceGUI").classes("tag")
            ui.label("Web Development").classes("tag")

        ui.separator().style(
            "background:rgba(255,255,255,.12)"
        )

        ui.label("راه‌های ارتباطی").classes(
            "text-lg font-bold self-start"
        )

        # Telegram
        with ui.element("a").props(
            'href="https://t.me/YOUR_TELEGRAM_ID" target="_blank" rel="noopener noreferrer"'
        ).classes("social-link"):

            with ui.row().classes("items-center gap-3"):
                ui.icon("send").classes(
                    "text-2xl text-purple-300"
                )
                ui.label("تلگرام").classes("font-bold")

            ui.icon("arrow-up-left").classes("text-gray-400")

        ui.separator().style(
            "background:rgba(255,255,255,.12)"
        )

        ui.label(
            "© 2026 محمد احمدی | تمامی حقوق محفوظ است"
        ).classes("text-xs muted text-center")

ui.run(
    host="127.0.0.1",
    port=8080,
    title="محمد احمدی",
    reload=False,
    show=False
)

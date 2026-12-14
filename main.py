
from nicegui import ui

# =========================
# Configuration
# =========================

NAME = "محمد احمدی"
TELEGRAM = "YOUR_TELEGRAM_ID"
DESCRIPTION = "اینجا جایی برای نمایش دنیای من است."
BIO = (
    "برنامه‌نویس Python و توسعه‌دهنده وب؛ "
    "علاقه‌مند به خلق تجربه‌های دیجیتال مدرن "
    "و ساخت پروژه‌های خلاقانه."
)

ui.page_title(f"{NAME} | Personal Profile")
ui.colors(primary="#a78bfa")

ui.add_head_html("""
<meta name="viewport" content="width=device-width, initial-scale=1">

<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Vazirmatn:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">

<style>
* {
    box-sizing: border-box;
    font-family: Vazirmatn, sans-serif !important;
}

html {
    scroll-behavior: smooth;
}

body {
    margin: 0;
    min-height: 100vh;
    overflow-x: hidden;
    color: #fff;
    background: #080b17;
}

body::before,
body::after {
    content: "";
    position: fixed;
    width: 420px;
    height: 420px;
    border-radius: 50%;
    filter: blur(110px);
    opacity: .23;
    pointer-events: none;
    z-index: 0;
    animation: floating 12s ease-in-out infinite alternate;
}

body::before {
    background: #7c3aed;
    top: -150px;
    right: -120px;
}

body::after {
    background: #0891b2;
    bottom: -180px;
    left: -120px;
    animation-delay: -5s;
}

@keyframes floating {
    from { transform: translate(0,0) scale(1); }
    to { transform: translate(80px,50px) scale(1.25); }
}

@keyframes appear {
    from {
        opacity: 0;
        transform: translateY(35px);
        filter: blur(8px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
        filter: blur(0);
    }
}

@keyframes avatarGlow {
    0%, 100% { box-shadow: 0 0 20px #8b5cf655; }
    50% { box-shadow: 0 0 45px #a78bfa99; }
}

@keyframes pulse {
    0%, 100% { box-shadow: 0 0 0 0 #22c55e66; }
    50% { box-shadow: 0 0 0 8px #22c55e00; }
}

@keyframes gradientMove {
    0% { background-position: 0% 50%; }
    50% { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}

@keyframes blink {
    50% { opacity: 0; }
}

.profile-wrapper {
    position: relative;
    z-index: 1;
    width: 100%;
    max-width: 520px;
    animation: appear 1s ease both;
}

.profile-card {
    position: relative;
    overflow: hidden;
    background: rgba(255,255,255,.055);
    border: 1px solid rgba(255,255,255,.13);
    backdrop-filter: blur(24px);
    -webkit-backdrop-filter: blur(24px);
    border-radius: 30px;
    padding: 38px 30px;
    box-shadow: 0 30px 100px #00000055;
}

.profile-card::before {
    content: "";
    position: absolute;
    top: 0;
    right: 15%;
    width: 70%;
    height: 1px;
    background: linear-gradient(90deg,transparent,#c4b5fd,transparent);
}

.avatar {
    width: 125px;
    height: 125px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 58px;
    background: linear-gradient(135deg,#7c3aed,#2563eb,#06b6d4);
    background-size: 200% 200%;
    animation: avatarGlow 3s ease-in-out infinite,
               gradientMove 6s ease infinite;
    border: 4px solid rgba(255,255,255,.18);
}

.name {
    font-size: 34px;
    font-weight: 900;
    background: linear-gradient(90deg,#fff,#c4b5fd,#818cf8,#fff);
    background-size: 250% auto;
    color: transparent;
    background-clip: text;
    -webkit-background-clip: text;
    animation: gradientMove 6s linear infinite;
}

.status-dot {
    width: 9px;
    height: 9px;
    background: #22c55e;
    border-radius: 50%;
    animation: pulse 2s infinite;
}

.status {
    display: flex;
    align-items: center;
    gap: 8px;
    color: #86efac;
    font-size: 12px;
}

.bio {
    color: #aab0c5;
    line-height: 2.2;
    font-size: 14px;
    max-width: 390px;
}

.social-link {
    display: flex;
    align-items: center;
    justify-content: space-between;
    width: 100%;
    padding: 16px 19px;
    border-radius: 17px;
    text-decoration: none !important;
    color: white !important;
    background: rgba(255,255,255,.055);
    border: 1px solid rgba(255,255,255,.10);
    transition: transform .3s ease, background .3s ease,
                border-color .3s ease, box-shadow .3s ease;
}

.social-link:hover {
    transform: translateY(-5px) scale(1.015);
    background: rgba(139,92,246,.16);
    border-color: #a78bfa88;
    box-shadow: 0 12px 30px #8b5cf622;
}

.social-icon {
    width: 43px;
    height: 43px;
    border-radius: 13px;
    display: flex;
    align-items: center;
    justify-content: center;
    background: #8b5cf626;
    color: #c4b5fd;
    font-size: 21px;
}

.skill {
    padding: 8px 14px;
    font-size: 12px;
    border-radius: 30px;
    color: #c4b5fd;
    background: #8b5cf61c;
    border: 1px solid #a78bfa33;
    transition: .3s;
}

.skill:hover {
    background: #8b5cf644;
    transform: translateY(-3px);
}

.section-title {
    color: #e5e7eb;
    font-size: 15px;
    font-weight: 700;
}

.footer {
    color: #606981;
    font-size: 11px;
}

.cursor {
    display: inline-block;
    animation: blink .8s infinite;
    color: #a78bfa;
}

@media(max-width:480px) {
    .profile-card {
        padding: 30px 19px;
        border-radius: 25px;
    }

    .name {
        font-size: 29px;
    }

    .avatar {
        width: 108px;
        height: 108px;
        font-size: 48px;
    }
}

@media(prefers-reduced-motion: reduce) {
    *, *::before, *::after {
        animation-duration: .01ms !important;
        animation-iteration-count: 1 !important;
        scroll-behavior: auto !important;
        transition-duration: .01ms !important;
    }
}
</style>
""")


# =========================
# Main Page
# =========================

with ui.column().classes(
    "w-full min-h-screen items-center justify-center px-4 py-12"
).style("direction:rtl"):

    with ui.column().classes("profile-wrapper items-center"):

        with ui.column().classes(
            "profile-card w-full items-center gap-5"
        ):

            # Avatar
            ui.html('<div class="avatar">👨🏻‍💻</div>')

            # Online status
            ui.html("""
            <div class="status">
                <span class="status-dot"></span>
                در دنیای برنامه‌نویسی
            </div>
            """)

            # Name
            ui.label(NAME).classes("name")

            # Job
            ui.label(
                "برنامه‌نویس Python و توسعه‌دهنده وب"
            ).classes(
                "text-base font-bold text-gray-200 text-center"
            )

            # Description
            ui.label(DESCRIPTION).classes(
                "text-sm text-purple-300 text-center"
            )

            ui.label(BIO).classes("bio text-center")

            # Skills
            with ui.row().classes(
                "w-full justify-center flex-wrap gap-2"
            ):
                for skill in ["Python", "NiceGUI", "Web Development"]:
                    ui.label(skill).classes("skill")

            ui.separator().classes("bg-white/10")

            # Social section
            ui.label("راه‌های ارتباطی").classes(
                "section-title self-start"
            )

            with ui.element("a").classes("social-link").props(
                f'href="https://t.me/{TELEGRAM}" target="_blank" rel="noopener noreferrer"'
            ):
                with ui.row().classes("items-center gap-3"):
                    with ui.element("div").classes("social-icon"):
                        ui.icon("send")
                    with ui.column().classes("gap-0"):
                        ui.label("تلگرام").classes("font-bold text-sm")
                        ui.label("با من در ارتباط باش").classes(
                            "text-xs text-gray-400"
                        )

                ui.icon("arrow-up-left").classes("text-gray-400")

            ui.separator().classes("bg-white/10")

            ui.label(
                "ساخته شده با ❤️ و Python"
            ).classes("footer text-center")

            ui.label(
                "© 2026 محمد احمدی"
            ).classes("footer text-center")


# =========================
# Run
# =========================

ui.run(
    host="127.0.0.1",
    port=8080,
    title="محمد احمدی | پروفایل",
    reload=False,
    show=False
)


from nicegui import ui

ui.page_title("صبر کنید...")

ui.add_head_html("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Vazirmatn:wght@400;500;600;700;800&display=swap');

* {
    font-family: 'Vazirmatn', sans-serif !important;
}

body {
    margin: 0;
    background:
        radial-gradient(circle at 20% 20%, #34305c, transparent 40%),
        radial-gradient(circle at 80% 80%, #243d55, transparent 40%),
        linear-gradient(135deg, #101323, #171b30);
    color: white;
}

.main-card {
    background: rgba(255,255,255,0.07);
    border: 1px solid rgba(255,255,255,0.13);
    backdrop-filter: blur(20px);
    border-radius: 30px;
    padding: 55px 35px;
    width: 90%;
    max-width: 550px;
    text-align: center;
    box-shadow: 0 25px 80px rgba(0,0,0,0.3);
}

.loader {
    width: 65px;
    height: 65px;
    border: 5px solid rgba(255,255,255,0.12);
    border-top-color: #a78bfa;
    border-radius: 50%;
    animation: spin 1s linear infinite;
    margin: auto;
}

@keyframes spin {
    to { transform: rotate(360deg); }
}

.subtitle {
    color: #a5abc3;
    line-height: 2.2;
}

.glow {
    color: #c4b5fd;
    text-shadow: 0 0 25px #8b5cf6;
}
</style>
""")

with ui.column().classes(
    "w-full min-h-screen items-center justify-center"
).style("direction: rtl; padding: 20px;"):

    with ui.column().classes("main-card items-center gap-5"):

        ui.html('<div style="font-size:65px">🚧</div>')

        ui.label("صبر کنید...").classes(
            "text-4xl font-extrabold glow"
        )

        ui.label("این سایت حالا حالاها تکمیل نخواهد شد!").classes(
            "text-xl font-bold"
        )

        ui.label(
            "ما هنوز در حال فکر کردن به این هستیم که اصلاً "
            "قرار است چه چیزی بسازیم! 😅"
        ).classes("subtitle text-base")

        ui.html('<div class="loader"></div>')

        ui.label("وضعیت پروژه: در دست بررسی توسط تنبلی").classes(
            "text-sm"
        ).style("color:#c4b5fd")

        ui.separator().style("background:rgba(255,255,255,0.15)")

        ui.label("© هنوز هیچ اتفاق خاصی نیفتاده است").classes(
            "text-xs"
        ).style("color:#777f9e")

ui.run(
    host="0.0.0.0",
    port=8080,
    title="صبر کنید...",
    reload=False
)

"""
ماژول کمکی برای فارسی‌نویسی بی‌نقص در نمودارهای Matplotlib و Seaborn.

مشکل کلاسیک Matplotlib:
    Matplotlib به‌طور پیش‌فرض حروف فارسی را جداجدا و از چپ به راست (برعکس) چاپ می‌کند.
راه‌حل:
    1. چسباندن حروف با `arabic_reshaper`
    2. اصلاح ترتیب نمایش (BiDi) با `python-bidi`
    3. انتخاب یک فونت فارسی موجود روی سیستم (مثل Vazirmatn، Tahoma یا Arial)

نحوه استفاده سریع:
    from templates.persian_plot import fa, setup_persian_matplotlib
    setup_persian_matplotlib()
    plt.title(fa("توزیع خطای مدل روی داده آزمون"))
"""

from __future__ import annotations

import matplotlib as mpl
from matplotlib import font_manager

try:
    import arabic_reshaper
    from bidi.algorithm import get_display
    _HAS_PERSIAN_LIBS = True
except ImportError:
    _HAS_PERSIAN_LIBS = False


def fa(text: str) -> str:
    """تبدیل متن فارسی (و ترکیبی فارسی/انگلیسی) به فرمت قابل نمایش صحیح در Matplotlib."""
    if not isinstance(text, str):
        text = str(text)
    if not _HAS_PERSIAN_LIBS:
        return text
    reshaped = arabic_reshaper.reshape(text)
    return get_display(reshaped)


def find_persian_font(preferred: list[str] | None = None) -> str | None:
    """یافتن اولین فونت فارسی نصب‌شده روی سیستم."""
    candidates = preferred or [
        "Vazirmatn",
        "Vazir",
        "IRANSans",
        "B Nazanin",
        "Tahoma",
        "Segoe UI",
        "DejaVu Sans",
    ]
    installed = {f.name for f in font_manager.fontManager.ttflist}
    for name in candidates:
        if name in installed:
            return name
    return None


def setup_persian_matplotlib(
    font_name: str | None = None,
    font_size: int = 11,
    dpi: int = 130,
) -> str | None:
    """تنظیم سراسری Matplotlib برای کیفیت مقاله + پشتیبانی از فونت فارسی."""
    chosen = font_name or find_persian_font()
    if chosen:
        mpl.rcParams["font.family"] = chosen
    mpl.rcParams["font.size"] = font_size
    mpl.rcParams["figure.dpi"] = dpi
    mpl.rcParams["axes.unicode_minus"] = False  # جلوگیری از خراب شدن علامت منفی
    mpl.rcParams["axes.spines.top"] = False
    mpl.rcParams["axes.spines.right"] = False
    return chosen


def inject_rtl_notebook_style() -> None:
    """تزریق استایل فارسی و فونت Vazirmatn در سلول‌های Markdown نوت‌بوک (JupyterLab / Colab)."""
    from IPython.display import HTML, display

    css = """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Vazirmatn:wght@300;400;500;700&display=swap');
    div[dir="rtl"] {
        direction: rtl;
        text-align: right;
        font-family: "Vazirmatn", "Tahoma", "Segoe UI", sans-serif !important;
        line-height: 1.95;
        font-size: 15px;
    }
    div[dir="rtl"] code, div[dir="rtl"] pre {
        direction: ltr;
        text-align: left;
        unicode-bidi: embed;
    }
    </style>
    """
    display(HTML(css))

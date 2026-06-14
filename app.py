"""
Football League Scraper
=======================
Streamlit app для збору даних з футбольних сайтів.
Базується на: MoAshour93/Construction_Crawl4AI_WebScraper (Apache-2.0)
Змінено та адаптовано для футбольних даних.
"""

import streamlit as st
import requests
from bs4 import BeautifulSoup
import markdownify
import pandas as pd
import re
import io
from datetime import datetime

# ─── Налаштування сторінки ────────────────────────────────────────────────────
st.set_page_config(
    page_title="⚽ Football League Scraper",
    page_icon="⚽",
    layout="wide",
)

# ─── CSS стилі ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
    .main-title {
        font-size: 2.2rem;
        font-weight: 700;
        color: #1a1a2e;
        margin-bottom: 0.2rem;
    }
    .subtitle {
        font-size: 1rem;
        color: #555;
        margin-bottom: 1.5rem;
    }
    .stButton > button {
        background-color: #16213e;
        color: white;
        border-radius: 8px;
        padding: 0.5rem 2rem;
        font-size: 1rem;
        border: none;
    }
    .stButton > button:hover {
        background-color: #0f3460;
    }
    .success-box {
        background-color: #d4edda;
        border-left: 4px solid #28a745;
        padding: 10px 15px;
        border-radius: 4px;
        margin: 10px 0;
    }
    .warning-box {
        background-color: #fff3cd;
        border-left: 4px solid #ffc107;
        padding: 10px 15px;
        border-radius: 4px;
        margin: 10px 0;
    }
</style>
""", unsafe_allow_html=True)

# ─── Заголовок ────────────────────────────────────────────────────────────────
st.markdown('<div class="main-title">⚽ Football League Scraper</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Збирай дані з футбольних сайтів — таблиці, результати, статистика</div>', unsafe_allow_html=True)

# ─── Швидкі посилання на ліги ─────────────────────────────────────────────────
st.markdown("### 🔗 Швидкі посилання (тест-сайти)")
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.markdown("**📚 Тренувальний сайт**")
    st.code("https://books.toscrape.com", language=None)
with col2:
    st.markdown("**🏴󠁧󠁢󠁥󠁮󠁧󠁿 Premier League**")
    st.code("https://fbref.com/en/comps/9/Premier-League-Stats", language=None)
with col3:
    st.markdown("**🇪🇸 La Liga**")
    st.code("https://fbref.com/en/comps/12/La-Liga-Stats", language=None)
with col4:
    st.markdown("**🇩🇪 Bundesliga**")
    st.code("https://fbref.com/en/comps/20/Bundesliga-Stats", language=None)

st.divider()

# ─── Введення URL ─────────────────────────────────────────────────────────────
url = st.text_input(
    "🌐 Вставте URL сторінки:",
    placeholder="https://books.toscrape.com",
    help="Почни з books.toscrape.com для тесту. Спортивні сайти можуть блокувати запити."
)

col_btn1, col_btn2 = st.columns([1, 5])
with col_btn1:
    scrape_btn = st.button("🚀 Зібрати дані", use_container_width=True)

# ─── Функції ──────────────────────────────────────────────────────────────────

def fetch_html(url: str) -> tuple[str | None, str | None]:
    """Завантажує HTML сторінки. Повертає (html, error)."""
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/120.0.0.0 Safari/537.36"
        ),
        "Accept-Language": "en-US,en;q=0.9",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    }
    try:
        response = requests.get(url, headers=headers, timeout=15)
        response.raise_for_status()
        return response.text, None
    except requests.exceptions.Timeout:
        return None, "⏱️ Час очікування вийшов (15 сек). Спробуй ще раз."
    except requests.exceptions.HTTPError as e:
        return None, f"❌ HTTP помилка: {e}"
    except requests.exceptions.ConnectionError:
        return None, "🔌 Не вдалося підключитися. Перевір URL та інтернет."
    except Exception as e:
        return None, f"❌ Помилка: {e}"


def html_to_markdown(html: str, base_url: str = "") -> str:
    """Конвертує HTML у читабельний Markdown."""
    soup = BeautifulSoup(html, "html.parser")

    # Видаляємо непотрібні теги
    for tag in soup(["script", "style", "nav", "footer", "head", "iframe", "noscript"]):
        tag.decompose()

    md = markdownify.markdownify(str(soup), heading_style="ATX", strip=["a"])
    # Прибираємо зайві порожні рядки
    md = re.sub(r'\n{3,}', '\n\n', md)
    return md.strip()


def extract_tables(html: str) -> list[pd.DataFrame]:
    """Витягує всі HTML-таблиці як DataFrame."""
    try:
        tables = pd.read_html(io.StringIO(html))
        return tables
    except Exception:
        return []


def clean_table(df: pd.DataFrame) -> pd.DataFrame:
    """Прибирає порожні рядки/стовпці з таблиці."""
    df = df.dropna(how="all").dropna(axis=1, how="all")
    df.columns = [str(c).strip() for c in df.columns]
    return df


def df_to_csv_bytes(df: pd.DataFrame) -> bytes:
    """Конвертує DataFrame у CSV байти для завантаження."""
    return df.to_csv(index=False).encode("utf-8")


# ─── Головна логіка ───────────────────────────────────────────────────────────
if scrape_btn:
    if not url or not url.startswith("http"):
        st.error("⚠️ Будь ласка, введи правильний URL (починається з http:// або https://)")
    else:
        with st.spinner(f"⏳ Завантажую {url} ..."):
            html, error = fetch_html(url)

        if error:
            st.error(error)
            st.markdown("""
            <div class="warning-box">
            <b>💡 Що спробувати:</b><br>
            • Перевір що URL правильний<br>
            • Спробуй спочатку <code>https://books.toscrape.com</code><br>
            • Деякі сайти блокують автоматичні запити — це нормально
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class="success-box">
            ✅ Сторінку завантажено успішно! ({len(html):,} символів HTML)
            </div>
            """, unsafe_allow_html=True)

            # ── Вкладки результатів ───────────────────────────────────────────
            tab1, tab2, tab3 = st.tabs(["📄 Markdown текст", "📊 Таблиці (CSV)", "🔍 Сирий HTML"])

            # ── Вкладка 1: Markdown ───────────────────────────────────────────
            with tab1:
                st.markdown("#### 📄 Вміст сторінки (Markdown формат)")
                md_content = html_to_markdown(html, base_url=url)
                st.text_area("Результат:", md_content, height=400)

                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                st.download_button(
                    label="⬇️ Завантажити .md файл",
                    data=md_content.encode("utf-8"),
                    file_name=f"scraped_{timestamp}.md",
                    mime="text/markdown",
                    use_container_width=True,
                )

            # ── Вкладка 2: Таблиці ────────────────────────────────────────────
            with tab2:
                st.markdown("#### 📊 Знайдені таблиці")
                tables = extract_tables(html)

                if not tables:
                    st.info("ℹ️ На цій сторінці не знайдено HTML-таблиць. Спробуй fbref.com або wikipedia.org.")
                else:
                    st.success(f"✅ Знайдено {len(tables)} таблиць(ю)")
                    for i, df in enumerate(tables):
                        df = clean_table(df)
                        if df.empty:
                            continue
                        with st.expander(f"📋 Таблиця {i+1} ({len(df)} рядків × {len(df.columns)} стовпців)"):
                            st.dataframe(df, use_container_width=True)
                            st.download_button(
                                label=f"⬇️ Завантажити таблицю {i+1} як CSV",
                                data=df_to_csv_bytes(df),
                                file_name=f"table_{i+1}_{timestamp}.csv",
                                mime="text/csv",
                                key=f"csv_{i}",
                            )

            # ── Вкладка 3: Сирий HTML ─────────────────────────────────────────
            with tab3:
                st.markdown("#### 🔍 Сирий HTML (перші 3000 символів)")
                st.code(html[:3000], language="html")

# ─── Підказки внизу ───────────────────────────────────────────────────────────
st.divider()
with st.expander("❓ Підказки та часті помилки"):
    st.markdown("""
    **Як користуватися:**
    1. Вставте URL у поле вище
    2. Натисніть «Зібрати дані»
    3. Перегляньте Markdown або таблиці
    4. Завантажте потрібний файл

    **Якщо сайт не завантажується:**
    - Спочатку протестуй на `https://books.toscrape.com`
    - FBref та Transfermarkt можуть блокувати — це нормально для Фази 1
    - Wikipedia відмінно підходить для тесту таблиць

    **Наступний крок (Фаза 4):**
    - Додати автоматичне розпізнавання таблиць ліги
    - Зберігати дані у базу даних
    - Порівнювати дані між тижнями
    """)

st.markdown(
    "<div style='text-align:center; color:#aaa; font-size:0.75rem; margin-top:1rem;'>"
    "Football Scraper v1.0 · Базується на MoAshour93/Construction_Crawl4AI_WebScraper (Apache-2.0)"
    "</div>",
    unsafe_allow_html=True
)

# ⚽ Football League Scraper

Простий веб-скрейпер для збору футбольних даних.  
Побудований на Streamlit. Для початківців. Один файл — одна команда.

> Базується на [MoAshour93/Construction_Crawl4AI_WebScraper](https://github.com/MoAshour93/Construction_Crawl4AI_WebScraper) (Apache-2.0)

---

## 🚀 Як запустити (перший раз)

### Крок 1 — Завантаж репозиторій
```bash
git clone https://github.com/ТВІй-АКАУНТ/football-scraper.git
cd football-scraper
```

### Крок 2 — Створи Python-середовище
```bash
python -m venv .venv
```

Активуй:
- **Windows:** `.venv\Scripts\activate`
- **Mac / Linux:** `source .venv/bin/activate`

### Крок 3 — Встанови пакети
```bash
pip install -r requirements.txt
```

### Крок 4 — Запусти застосунок
```bash
streamlit run app.py
```

Браузер відкриється автоматично на `http://localhost:8501`

---

## 🧪 Як тестувати

**День 1 — простий тест:**
```
https://books.toscrape.com
```
Очікуваний результат: Markdown з текстом сторінки + кнопка завантаження.

**День 2 — тест таблиць:**
```
https://en.wikipedia.org/wiki/2023–24_Premier_League
```
Очікуваний результат: Таблиця ліги у вкладці «Таблиці (CSV)».

**Фаза 3 — реальні дані:**
```
https://fbref.com/en/comps/9/Premier-League-Stats
```
⚠️ Може бути заблокований. Якщо не працює — це нормально для Фази 1.

---

## 📁 Структура файлів

```
football-scraper/
├── app.py              ← головний файл (запускати цей)
├── requirements.txt    ← список пакетів
├── README.md           ← цей файл
├── LICENSE             ← Apache-2.0 (обов'язково зберегти)
├── output/             ← сюди зберігаються скачані файли
└── notes/              ← твої нотатки по проєкту
```

---

## ❓ Часті помилки

| Помилка | Що робити |
|---------|-----------|
| `streamlit: command not found` | Запусти `pip install streamlit` |
| `ModuleNotFoundError` | Перевір що `.venv` активований |
| Сайт не завантажується | Спробуй `books.toscrape.com` |
| Таблиці не знайдені | Спробуй Wikipedia — там точно є таблиці |

---

## 📋 Канбан (план фаз)

- [x] **Фаза 0** — Створити репо з starter-коду
- [x] **Фаза 1** — Запустити застосунок локально
- [x] **Фаза 2** — Прибрати зайве, перейменувати файли
- [ ] **Фаза 3** — Скрейпнути першу тестову сторінку
- [ ] **Фаза 4** — Додати CSV-вивантаження таблиць
- [ ] **Фаза 5** — Автоматизувати збір по 3 лігах

---

## 📜 Ліцензія

Apache-2.0 — можна вільно змінювати та використовувати.  
Зберігай файл `LICENSE` у репозиторії.

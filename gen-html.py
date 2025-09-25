#!/usr/bin/env python3
# coding: utf-8

from pathlib import Path

OUT_DIR = Path("dist")
OUT_DIR.mkdir(exist_ok=True)

data = {
    "org_title": "Факультет Программирования — Проектный центр",
    "org_name": "Университет «Синергия»",
    "address": "г. Москва, Ленинградский пр-т, д. 80Б корпус 5",
    "contact": "email: synergy@synergy.ru, тел.: +7 495 800–10–01",
    "description": (
        "Здесь студенты участвуют в проектной деятельности, выполняют практические задания и получают наставничество."
    ),
    "logo":"https://upload.wikimedia.org/wikipedia/commons/1/13/%D0%A1%D0%98%D0%9D%D0%95%D0%A0%D0%93%D0%98%D0%AF_%D0%A3%D0%BD%D0%B8%D0%B2%D0%B5%D1%80%D1%81%D0%B8%D1%82%D0%B5%D1%82_%D0%9B%D0%BE%D0%B3%D0%BE%D1%82%D0%B8%D0%BF.png"
}


HTML_TEMPLATE = f"""<!doctype html>
<html lang="ru">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width,initial-scale=1" />
  <title>{data['org_title']}</title>
  <link rel="stylesheet" href="styles.css" />
  <link href="https://fonts.googleapis.com/css2?family=Roboto:wght@400;500;700&display=swap" rel="stylesheet">
</head>
<body>
  <header class="site-header">
    <div class="header-inner">
      <img class="logo" src="{data['logo']}" alt="{data['org_name']}" />
      <h1 class="main-title">{data['org_title']}</h1>
    </div>
  </header>

  <main class="content">
    <section class="org-info">
      <h2>{data['org_name']}</h2>
      <p class="description">{data['description']}</p>
      <ul class="contact-list">
        <li><strong>Адрес:</strong> {data['address']}</li>
        <li><strong>Контакты:</strong> {data['contact']}</li>
      </ul>
    </section>
  </main>

  <footer class="site-footer">
    © {data['org_name']}
  </footer>
</body>
</html>
"""

CSS_TEMPLATE = """/* styles.css — стиль в духе Университета Синергия */

/* Подключение шрифта Roboto */
@import url('https://fonts.googleapis.com/css2?family=Roboto:wght@400;500;700&display=swap');

:root {
  --color-primary: #005BBB;    /* акцентный цвет — заменить на брендбук */
  --color-text: #1F1F1F;
  --color-muted: #666666;
  --color-bg: #F5F6F7;
  --font-main: 'Roboto', sans-serif;
  --max-width: 900px;
}

* { box-sizing: border-box; }

body {
  margin: 0;
  padding: 0;
  background-color: var(--color-bg);
  color: var(--color-text);
  font-family: var(--font-main);
  line-height: 1.5;
}

.site-header {
  background-color: #fff;
  border-bottom: 2px solid var(--color-primary);
  padding: 16px 0;
}

.header-inner {
  display: flex;
  align-items: center;
  max-width: var(--max-width);
  margin: 0 auto;
  padding: 16px;
}

.logo {
  height: 60px;      /* увеличил для видимости */
  width: auto;       /* сохраняем пропорции */
  margin-right: 16px;
}

.main-title {
  margin: 0;
  font-size: 24px;
  color: var(--color-primary);
}

.content {
  max-width: var(--max-width);
  margin: 32px auto;
  padding: 0 16px;
}

.org-info h2 {
  margin-top: 0;
  color: var(--color-primary);
}

.description {
  margin: 16px 0;
  font-size: 17px;
}

.contact-list {
  list-style: none;
  padding-left: 0;
  color: var(--color-muted);
}

.contact-list li {
  margin-bottom: 6px;
}

.site-footer {
  text-align: center;
  padding: 16px 0;
  color: var(--color-muted);
  font-size: 14px;
  border-top: 1px solid var(--color-muted);
}
"""

(OUT_DIR / "index.html").write_text(HTML_TEMPLATE, encoding="utf-8")
(OUT_DIR / "styles.css").write_text(CSS_TEMPLATE, encoding="utf-8")

print("Файлы сгенерированы в папке:", OUT_DIR.resolve())

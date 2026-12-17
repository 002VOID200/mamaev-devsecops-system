from docx import Document
from pptx import Presentation

# ===== ЗАМЕНЫ =====
REPL = {
    "[Название системы]": "Платная парковка",
    "[НАЗВАНИЕ СИСТЕМЫ]": "ПЛАТНАЯ ПАРКОВКА",
    "[Фамилия Имя Отчество]": "Мамаев Исмаил Исламович",
    "[3П1.24 / 3П2.24 / 3П3.24], 3 курс": "ЗП2.24, 3 курс",
    "[3П1.24 / 3П2.24 / 3П3.24]": "ЗП2.24",
    "3203.ВДО.F.26О Введение в DevSecOps": "3203.ВДО.F260 Введение в DevSecOps",
    "[организация из вашей предметной области] (условно)": "управляющая компания (условно)",
    "ЭкоВывоз": "Платная парковка",
    "ЭКОВЫВОЗ": "ПЛАТНАЯ ПАРКОВКА",
    "Алиев Руслан Магомедович": "Мамаев Исмаил Исламович",
    "ЗП0.24": "ЗП2.24",
    "вывоз мусора": "парковка",
    "мусора": "парковки",
}

# ===== КОРОТКИЙ ТЕКСТ ПОД ЗАГОЛОВКИ (ПАСПОРТ) =====
SECTIONS = {
    "Актуальность и проблемная ситуация": "Учёт стоянок ведётся вручную: нет статуса и уведомлений, данные теряются.",
    "Целевая аудитория и заказчик": "Пользователи — автовладельцы; заказчик — управляющая компания (условно).",
    "Цель проекта": "Создать систему «Платная парковка» из трёх сервисов за API Gateway.",
    "Задачи проекта": "Анализ, C4, три сервиса, gateway, compose, проверки, CI, Docker Hub.",
    "Ожидаемый продукт и критерии готовности": "Система запускается docker compose up; CRUD, кэш Redis, 429, 404, X-Upstream, сохранение данных, CI, образы 1.0.",
    "1.1. Исходные данные и ограничения": "10 часов, один разработчик, локальный запуск, имитация платёжного сервиса.",
    "1.2. Существующий процесс и аналоги": "Ручной учёт → микросервисы + PostgreSQL + Redis.",
    "1.3. Выводы по анализу": "Выбрана микросервисная архитектура с API Gateway, PostgreSQL и Redis.",
    "2.1. Концепция решения": "motorists-service (:8081), parking-sessions-service (:8082) ×2, notify-service (:8083), gateway :8080, PostgreSQL 16, Redis 7.",
    "2.2. Ресурсы, инструменты и ограничения": "Java 21, Spring Boot 3.3.5, PostgreSQL 16, Redis 7, nginx, Docker Compose, GitHub Actions, Docker Hub.",
    "2.3. Критерии готовности": "Запуск одной командой, CRUD, кэш MISS → HIT, 429, 404, X-Upstream, сохранение данных, CI, образы 1.0.",
    "3.1. Этапы реализации и контрольные точки": "0–2 окружение и Git; 3–5 сервисы; 6 gateway; 7 compose; 8–9 проверки; 10 Docker Hub; 11 CI; 12 C4; 13 безопасность; 14 v1.0.0; 15 README.",
    "3.2. Ключевые профессиональные решения": "HTTP-проверка автовладельца; кэш Redis; единая точка входа nginx.",
    "3.3. Изменения по ходу проекта": "Добавлены RedisConfig, limit_req_status 429, sleep 2 в check.sh.",
    "3.4. Личный вклад": "Код сервисов, gateway/nginx.conf, docker-compose.yml, scripts/check.sh, CI, docs/architecture.md, portfolio/.",
    "4.1. Итоговый продукт": "Три сервиса + Dockerfile, compose, gateway, check.sh, CI, образы 1.0, C4, тег v1.0.0.",
    "4.2. Методика проверки": "curl через gateway, чек-лист безопасности, check.sh, CI.",
    "4.3. Результаты проверки и доработки": "CRUD 200; кэш MISS → HIT; 404; 429; X-Upstream 2 IP; down/up — данные на месте.",
    "5.1. Достигнутый результат и практическая ценность": "Цель достигнута: система запускается, проверки пройдены, CI зелёный, образы в Docker Hub, v1.0.0.",
    "5.2. Ограничения и риски": "Нет аутентификации; платёжный сервис имитирован; локальный запуск.",
    "5.3. Профессиональная рефлексия": "Git-процесс, Docker/Compose, nginx, Spring Boot, PostgreSQL, Redis, CI, DevSecOps.",
    "5.4. Развитие проекта": "JWT, реальный платёжный сервис, Kubernetes, мониторинг.",
}

def rep_par(p):
    full = p.text
    for old, new in REPL.items():
        full = full.replace(old, new)
    if full != p.text:
        for r in p.runs:
            r.text = ""
        if p.runs:
            p.runs[0].text = full
        else:
            p.add_run(full)

def rep_cell(cell):
    for p in cell.paragraphs:
        rep_par(p)
    for t in cell.tables:
        for row in t.rows:
            for c in row.cells:
                rep_cell(c)

# ===== ПАСПОРТ =====
doc = Document("Pasport_proekta_Mamaev.docx")
for p in doc.paragraphs:
    rep_par(p)
for t in doc.tables:
    for row in t.rows:
        for cell in row.cells:
            rep_cell(cell)

# удалить "Рекомендуемый объём..."
for p in list(doc.paragraphs):
    if p.text.strip().startswith("Рекомендуемый объём"):
        p._element.getparent().remove(p._element)

# вставить короткий текст под заголовки
for heading, body in SECTIONS.items():
    for p in doc.paragraphs:
        if p.text.strip() == heading:
            new_p = doc.add_paragraph(body)
            p._element.addnext(new_p._element)
            break

doc.save("Pasport_proekta_Mamaev.docx")
print("OK: паспорт заполнен")

# ===== ПРЕЗЕНТАЦИЯ =====
prs = Presentation("Prezentatsiya_Mamaev.pptx")

def rep_tf(tf):
    for p in tf.paragraphs:
        for run in p.runs:
            for old, new in REPL.items():
                if old in run.text:
                    run.text = run.text.replace(old, new)

for slide in prs.slides:
    for shape in slide.shapes:
        if shape.has_text_frame:
            rep_tf(shape.text_frame)
        if shape.has_table:
            for row in shape.table.rows:
                for cell in row.cells:
                    rep_tf(cell.text_frame)

prs.save("Prezentatsiya_Mamaev.pptx")
print("OK: презентация обновлена")

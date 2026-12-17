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

# ===== ТЕКСТ ПОД ЗАГОЛОВКИ =====
SECTIONS = {
    "Актуальность и проблемная ситуация": "Платная парковка в городских условиях требует точного учёта стоянок автомобилей и их оплаты. Сейчас учёт ведётся вручную или в разрозненных таблицах: автовладелец не получает подтверждения, диспетчер не видит статус оплаты, данные теряются. Проблема подтверждена анализом текущего процесса: отсутствует единая точка входа, статус стоянки и автоматическое уведомление.",
    "Целевая аудитория и заказчик": "Пользователи — автовладельцы, которые оставляют заявки на стоянку и проверяют её статус. Заказчик — управляющая компания (условно), которая ведёт учёт стоянок и оплаты.",
    "Цель проекта": "Создать и запустить в контейнерах систему «Платная парковка» из трёх сервисов за API Gateway, которая принимает заявки автовладельцев, проверяет их, хранит стоянки в PostgreSQL, кэширует список в Redis и отправляет уведомления.",
    "Задачи проекта": "1) проанализировать процесс учёта стоянок и аналоги; 2) спроектировать архитектуру (C4 Context, Container, Component); 3) реализовать три сервиса на Java 21 (Spring Boot) с Dockerfile; 4) настроить API Gateway (nginx); 5) написать docker-compose.yml; 6) провести проверки, настроить CI и опубликовать образы.",
    "Ожидаемый продукт и критерии готовности": "Продукт — работающая система из трёх сервисов за API Gateway с PostgreSQL 16 и Redis 7. Критерии: docker compose up -d --build; CRUD через gateway; кэш Redis MISS → HIT; лимит 429; 404 на чужие адреса; две копии сервиса 2 (X-Upstream); данные сохраняются после down/up; CI зелёный; образы в Docker Hub с тегом 1.0; схемы C4 в docs/architecture.md.",
    "1.1. Исходные данные и ограничения": "10 академических часов, один разработчик; локальный запуск через Docker Compose; имитация внешней системы (платёжный сервис) через notify-service; тема: «Платная парковка», группа ЗП2.24.",
    "1.2. Существующий процесс и аналоги": "Текущий процесс — таблица/тетрадь, нет статуса и уведомлений. Аналоги: онлайн-парковка (есть учёт и уведомления), локальная система (частично), наше решение — три сервиса + gateway + PostgreSQL + Redis.",
    "1.3. Выводы по анализу": "Выбрана микросервисная архитектура с API Gateway, PostgreSQL и Redis: она обеспечивает единую точку входа, кэширование списка стоянок и масштабирование (две копии parking-sessions-service).",
    "2.1. Концепция решения": "Система построена из трёх сервисов: motorists-service (:8081) — автовладельцы, parking-sessions-service (:8082) ×2 — стоянки с кэшем Redis, notify-service (:8083) — уведомления в лог. Наружу открыт только API Gateway (nginx :8080). Схемы C4 — в docs/architecture.md.",
    "2.2. Ресурсы, инструменты и ограничения": "Java 21, Spring Boot 3.3.5; PostgreSQL 16; Redis 7; nginx; Docker, Docker Compose; GitHub Actions; Docker Hub.",
    "2.3. Критерии готовности": "Система запускается docker compose up -d --build; CRUD через gateway; кэш MISS → HIT; 429; 404; две копии сервиса 2 (X-Upstream); сохранение данных после down/up; CI зелёный; образы 1.0; C4.",
    "3.1. Этапы реализации и контрольные точки": "0–2: окружение, Git, структура; 3: notify-service; 4: motorists-service; 5: parking-sessions-service; 6: API Gateway; 7: docker-compose.yml; 8: проверки; 9: scripts/check.sh; 10: Docker Hub; 11: CI; 12: C4; 13: безопасность; 14: конфликт + v1.0.0; 15: README.",
    "3.2. Ключевые профессиональные решения": "1) Проверка автовладельца через HTTP (RestTemplate) — слабая связанность сервисов. 2) Кэш Redis: RedisTemplate<String, Object> + GenericJackson2JsonRedisSerializer — MISS → HIT. 3) Единая точка входа: nginx + internal-сеть backend — наружу только 8080.",
    "3.3. Изменения по ходу проекта": "Добавлен RedisConfig (Spring Boot 3.x не создаёт RedisTemplate<String,Object> автоматически). Добавлен limit_req_status 429 в nginx. В check.sh добавлена пауза sleep 2 перед проверкой X-Upstream.",
    "3.4. Личный вклад": "Файлы: motorists-service/, parking-sessions-service/, notify-service/, gateway/nginx.conf, docker-compose.yml, scripts/check.sh, .github/workflows/ci.yml, docs/architecture.md, README.md, portfolio/. Коммиты — в истории GitHub (23 коммита), Pull Request — в ветках feature/...",
    "4.1. Итоговый продукт": "Три сервиса на Java 21 + Dockerfile (двухэтапная сборка, не root), docker-compose.yml (6 сервисов + db + redis), API Gateway nginx, scripts/check.sh, CI в GitHub Actions, образы 002void200/parking-motorists:1.0, 002void200/parking-parking-sessions:1.0, 002void200/parking-notify:1.0, docs/architecture.md, docs/security-checklist.md, git-conflict.md, тег v1.0.0.",
    "4.2. Методика проверки": "Сценарии curl через gateway (создание автовладельца, создание сеанса стоянки, GET списка — MISS → HIT), чек-лист безопасности, scripts/check.sh, CI в GitHub Actions.",
    "4.3. Результаты проверки и доработки": "GET/POST /api/motorists — 200; POST /api/parking-sessions — 200; кэш MISS → HIT; 404 /unknown — 404; rate limit 20 запросов — 429; X-Upstream — 2 IP; down/up — данные на месте. Изменено: limit_req_status 429, sleep 2 в check.sh, RedisConfig.",
    "5.1. Достигнутый результат и практическая ценность": "Цель достигнута: система запускается одной командой, проходит все проверки, CI зелёный, образы в Docker Hub, тег v1.0.0. Практическая ценность — единая точка входа, кэш, уведомления, безопасность.",
    "5.2. Ограничения и риски": "Нет аутентификации (учебный проект). Платёжный сервис имитирован (notify-service). Локальный запуск, не production.",
    "5.3. Профессиональная рефлексия": "Git-процесс (ветки, PR, конфликт), Docker/Compose, nginx, Spring Boot, PostgreSQL, Redis, CI, DevSecOps-чек-лист, оформление портфолио.",
    "5.4. Развитие проекта": "Аутентификация (JWT), реальный платёжный сервис, Kubernetes, мониторинг.",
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

doc = Document("Pasport_proekta_Mamaev.docx")
for p in doc.paragraphs:
    rep_par(p)
for t in doc.tables:
    for row in t.rows:
        for cell in row.cells:
            rep_cell(cell)

for heading, body in SECTIONS.items():
    for p in doc.paragraphs:
        if p.text.strip() == heading:
            new_p = doc.add_paragraph(body)
            p._element.addnext(new_p._element)
            break

doc.save("Pasport_proekta_Mamaev.docx")
print("OK: паспорт")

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
print("OK: презентация")

from pptx import Presentation
from pptx.util import Pt

prs = Presentation("Prezentatsiya_Mamaev.pptx")

REPL = {
    "[Название системы]": "Платная парковка",
    "[НАЗВАНИЕ СИСТЕМЫ]": "Платная парковка",
    "[3П._24]": "ЗП2.24",
    "[3П1.24 / 3П2.24 / 3П3.24]": "ЗП2.24",
    "[Фамилия Имя Отчество]": "Мамаев Исмаил Исламович",
    "ЭкоВывоз": "Платная парковка",
    "ЭКОВЫВОЗ": "ПЛАТНАЯ ПАРКОВКА",
    "Алиев Руслан Магомедович": "Мамаев Исмаил Исламович",
    "ЗП0.24": "ЗП2.24",
}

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

SLIDE_TEXT = {
    2: ["Платная парковка — система из трёх сервисов за API Gateway",
        "Проблема: ручной учёт стоянок",
        "Цель: система из трёх сервисов",
        "Задачи: анализ, C4, сервисы, gateway, compose, CI",
        "Критерии: запуск, CRUD, кэш, 429, 404, X-Upstream"],
    3: ["Проблема: учёт стоянок вручную",
        "Цель: система «Платная парковка»",
        "Задачи: анализ, C4, сервисы, gateway, compose, CI",
        "Критерии: запуск, CRUD, кэш, 429, 404, X-Upstream"],
    4: ["Микросервисы + PostgreSQL + Redis",
        "motorists-service, parking-sessions-service ×2, notify-service, gateway :8080",
        "C4 Container — docs/architecture.md",
        "Наружу открыт только gateway :8080"],
    5: ["Git-процесс: main/develop/feature, PR",
        "HTTP-проверка автовладельца",
        "Кэш Redis: MISS → HIT",
        "Dockerfile: 2-stage, не root",
        "Сети frontend/backend (internal)",
        "Docker Hub + GitHub Actions CI",
        "Этапы: Git → Docker → Compose → Gateway → C4 → CI → DevSecOps → Портфолио"],
    6: ["7 контейнеров Up/healthy", "CRUD: 200", "Кэш Redis: MISS → HIT",
        "429 rate limit", "404 на чужие адреса", "X-Upstream: 2 IP",
        "Данные сохраняются после down/up"],
    7: ["Цель достигнута", "Ценность: единая точка входа, кэш, уведомления, безопасность",
        "Ограничения: нет аутентификации, локальный запуск",
        "Развитие: JWT, платёжный сервис, Kubernetes, мониторинг"],
    8: ["Docker Docs — https://docs.docker.com/compose/",
        "nginx docs — https://nginx.org/en/docs/http/ngx_http_limit_req_module.html",
        "OWASP Top 10 — https://owasp.org/Top10/",
        "Spring Boot — https://docs.spring.io/spring-boot/",
        "PostgreSQL — https://www.postgresql.org/docs/16/",
        "Redis — https://redis.io/docs/"],
    9: ["Репозиторий: github.com/002VOID200/mamaev-devsecops-system",
        "Docker Hub: hub.docker.com/u/002void200",
        "CI: GitHub Actions",
        "Архитектура: docs/architecture.md"],
}

slides = list(prs.slides)
for idx, lines in SLIDE_TEXT.items():
    if idx - 1 < len(slides):
        slide = slides[idx - 1]
        for shape in slide.shapes:
            if shape.has_text_frame and shape.text_frame.text.strip():
                tf = shape.text_frame
                for line in lines:
                    p = tf.add_paragraph()
                    run = p.add_run()
                    run.text = line
                    run.font.size = Pt(13)
                break

prs.save("Prezentatsiya_Mamaev.pptx")
print("OK: презентация обновлена")

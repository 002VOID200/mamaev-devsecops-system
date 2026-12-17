# Платная парковка: система из трёх сервисов за API Gateway

Итоговая работа по дисциплине «Введение в DevSecOps».
Студент: Мамаев Исмаил Исламович, группа ЗП2.24.

## Состав системы

- API Gateway (nginx, :8080) — единая точка входа, лимит 5r/s, 404 на чужие адреса
- motorists-service (:8081) — справочник автовладельцев (таблица motorists)
- parking-sessions-service (:8082) x2 — стоянки (таблица parking_sessions), кэш Redis
- notify-service (:8083) — уведомления в лог
- PostgreSQL 16 — база parking
- Redis 7 — кэш

## Запуск

    cp .env.example .env
    chmod 600 .env
    docker compose up -d --build
    docker compose ps

## Проверка

    curl -X POST http://localhost:8080/api/motorists -H "Content-Type: application/json" -d '{"fullName":"Иванов Иван","phone":"+79990000000"}'
    curl -X POST http://localhost:8080/api/parking-sessions -H "Content-Type: application/json" -d '{"motoristId":1,"carNumber":"А123ВС05","zone":"A","hours":2,"paid":true}'
    ./scripts/check.sh

## Образы Docker Hub

- 002void200/parking-motorists:1.0
- 002void200/parking-parking-sessions:1.0
- 002void200/parking-notify:1.0

## CI

GitHub Actions: .github/workflows/ci.yml

## Архитектура

docs/architecture.md

## Безопасность

docs/security-checklist.md

## Портфолио

- Паспорт проекта: portfolio/Pasport_proekta_Mamaev.pdf
- Презентация: portfolio/Prezentatsiya_Mamaev.pdf
- Отчёт со скриншотами: portfolio/Otchet_Mamaev.pdf

## Портфолио

- Паспорт проекта: [portfolio/Pasport_proekta_Mamaev.pdf](portfolio/Pasport_proekta_Mamaev.pdf)
- Презентация: [portfolio/Prezentatsiya_Mamaev.pdf](portfolio/Prezentatsiya_Mamaev.pdf)
- Отчёт со скриншотами: [portfolio/Otchet_Mamaev.pdf](portfolio/Otchet_Mamaev.pdf)

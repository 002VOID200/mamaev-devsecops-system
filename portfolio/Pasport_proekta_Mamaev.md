# ПАСПОРТ ПРОЕКТА
## Платная парковка: система из трёх сервисов за API Gateway

Студент: Мамаев Исмаил Исламович
Группа: ЗП2.24, 3 курс
Специальность: 09.02.07 Информационные системы и программирование
Дисциплина: 3203.ВДО.F260 Введение в DevSecOps
Руководитель: К.И. Агарьев
Учебный заказчик: управляющая компания (условно)
Форма обучения: очная
Махачкала, 2026

---

## Введение

### Актуальность и проблема

Платная парковка в городских условиях требует учёта стоянок автомобилей и их оплаты. Сейчас учёт ведётся вручную или в разрозненных таблицах: автовладелец не получает подтверждения, диспетчер не видит статус оплаты, данные теряются.

### Цель проекта

Создать и запустить в контейнерах систему «Платная парковка» из трёх сервисов за API Gateway, которая принимает заявки автовладельцев, проверяет их, хранит стоянки в PostgreSQL, кэширует список в Redis и отправляет уведомления.

### Задачи

1. Проанализировать процесс учёта стоянок и аналоги.
2. Спроектировать архитектуру (C4 Context, Container, Component).
3. Реализовать три сервиса на Java 21 (Spring Boot) с Dockerfile.
4. Настроить API Gateway (nginx): маршруты, лимит 5r/s, 404, две копии сервиса 2.
5. Написать docker-compose.yml (6 сервисов, healthcheck, volume, сети).
6. Провести проверки (сценарий, кэш, 429, 404, X-Upstream, сохранение данных).
7. Настроить CI в GitHub Actions и опубликовать образы в Docker Hub.
8. Оформить портфолио (паспорт, презентация, отчёт).

---

## 1. Аналитическое основание

### 1.1 Исходные данные и ограничения

- 10 академических часов, один разработчик.
- Локальный запуск через Docker Compose.
- Имитация внешней системы (платёжный сервис) через notify-service.
- Тема: «Платная парковка», группа ЗП2.24.

### 1.2 Существующий процесс и аналоги

| Критерий | Текущий процесс (таблица) | Аналог 1 | Аналог 2 | Аналог 3 | Наше решение |
|---|---|---|---|---|---|
| Единая точка входа | нет | да | да | да | API Gateway (nginx) |
| Хранение в БД | Excel | да | да | да | PostgreSQL 16 |
| Кэш | нет | да | да | нет | Redis 7 |
| Уведомления | вручную | да | да | да | notify-service |
| Контейнеризация | нет | да | да | да | Docker Compose |
| Безопасность | нет | частично | да | частично | DevSecOps чек-лист |

### 1.3 Выводы

Выбрана микросервисная архитектура с API Gateway, PostgreSQL и Redis, потому что она обеспечивает единую точку входа, кэширование и масштабирование (две копии сервиса 2).

---

## 2. Проектное решение

### 2.1 Концепция

Три сервиса + gateway + БД + кэш:
- `motorists-service` (:8081) — автовладельцы (`motorists`: full_name, phone)
- `parking-sessions-service` (:8082) ×2 — стоянки (`parking_sessions`: motorist_id, car_number, zone, hours, paid)
- `notify-service` (:8083) — уведомления в лог
- `gateway` (nginx :8080) — маршруты `/api/motorists`, `/api/parking-sessions`, `/api/notifications`
- PostgreSQL 16, Redis 7

Схемы C4 — в `docs/architecture.md`.

### 2.2 Инструменты и ограничения

| Инструмент | Назначение |
|---|---|
| Java 21, Spring Boot 3.3.5 | Сервисы |
| PostgreSQL 16 | База данных |
| Redis 7 | Кэш |
| nginx | API Gateway |
| Docker, Docker Compose | Контейнеризация |
| GitHub Actions | CI |
| Docker Hub | Реестр образов |

### 2.3 Критерии готовности

| Критерий | Как проверяется | Доказательство |
|---|---|---|
| Система запускается | `docker compose up -d --build` | `docker compose ps` — 7 контейнеров Up |
| CRUD сервисов | `curl` через gateway | Ответы 200 |
| Кэш Redis | 2× GET `/api/parking-sessions` | Логи: `CACHE MISS` → `CACHE HIT` |
| Rate limit 429 | 20 запросов подряд | Ответы 429 |
| 404 на чужие адреса | `curl /unknown` | 404 |
| Две копии сервиса 2 | `X-Upstream` | Два разных IP |
| Сохранение данных | `down` / `up` | Данные остались |
| CI | GitHub Actions | Зелёная сборка |
| Образы | Docker Hub | Теги 1.0 |

---

## 3. Разработка и реализация

### 3.1 Этапы

| Этап | Результат | Решение |
|---|---|---|
| 0–2 | Окружение, Git, структура | WSL, Docker Desktop, ветки main/develop |
| 3 | notify-service | Spring Boot, порт 8083 |
| 4 | motorists-service | JPA + PostgreSQL, порт 8081 |
| 5 | parking-sessions-service | JPA + Redis + HTTP-вызовы, порт 8082 |
| 6 | API Gateway | nginx, лимит 5r/s, 404, X-Upstream |
| 7 | docker-compose.yml | 6 сервисов, healthcheck, volume, сети |
| 8 | Проверки | Сценарий, кэш, 429, 404, балансировка |
| 9 | scripts/check.sh | Скрипт самопроверки |
| 10 | Docker Hub | Три образа с тегом 1.0 |
| 11 | CI | GitHub Actions |
| 12 | C4 | docs/architecture.md |
| 13 | Безопасность | Чек-лист |
| 14 | Конфликт + релиз | git-conflict.md, тег v1.0.0 |
| 15 | README | Запуск и проверка |

### 3.2 Ключевые решения

1. **Проверка автовладельца через HTTP** — проблема: сервис 2 не должен обращаться к БД сервиса 1 напрямую; основание: независимость сервисов; решение: `RestTemplate.getForObject`; эффект: слабая связанность.
2. **Кэш Redis** — проблема: частые GET списка; основание: Redis 7; решение: `RedisTemplate<String, Object>` с `GenericJackson2JsonRedisSerializer`; эффект: MISS → HIT.
3. **Единая точка входа** — проблема: прямые порты сервисов; основание: безопасность; решение: nginx + `internal: true` для backend; эффект: наружу только 8080.

### 3.3 Изменения после ошибок

- Добавлен `RedisConfig` — Spring Boot 3.x не создаёт `RedisTemplate<String, Object>` автоматически.
- Добавлен `limit_req_status 429` в nginx — по умолчанию возвращался 503.
- В `check.sh` добавлена пауза `sleep 2` перед проверкой X-Upstream — 20 запросов rate limit «съедали» квоту.

### 3.4 Личный вклад

Файлы: `motorists-service/`, `parking-sessions-service/`, `notify-service/`, `gateway/nginx.conf`, `docker-compose.yml`, `scripts/check.sh`, `.github/workflows/ci.yml`, `docs/architecture.md`, `README.md`, `portfolio/`. Коммиты — в истории GitHub, Pull Request — в ветках `feature/...`.

---

## 4. Продукт и проверка

### 4.1 Что готово

- Три сервиса на Java 21 + Dockerfile (двухэтапная сборка, не root)
- `docker-compose.yml` — 6 сервисов + db + redis
- API Gateway nginx
- `scripts/check.sh`
- CI в GitHub Actions
- Образы: `002void200/parking-motorists:1.0`, `002void200/parking-parking-sessions:1.0`, `002void200/parking-notify:1.0`
- `docs/architecture.md`, `docs/security-checklist.md`, `git-conflict.md`
- Тег `v1.0.0`

### 4.2 Методика проверки

Сценарии `curl` через gateway, чек-лист безопасности, `scripts/check.sh`, CI.

### 4.3 Результаты

| Что проверяли | Ожидание | Факт | Что изменено |
|---|---|---|---|
| `GET /api/motorists` | 200 | 200 | — |
| `POST /api/motorists` | 200 + id | 200 + id | — |
| `POST /api/parking-sessions` | 200 + id | 200 + id | — |
| Кэш Redis | MISS → HIT | MISS → HIT | — |
| 404 `/unknown` | 404 | 404 | — |
| Rate limit 20 запросов | 429 | 429 | `limit_req_status 429` |
| X-Upstream | 2 IP | 2 IP | `sleep 2` в check.sh |
| `down`/`up` | данные на месте | данные на месте | volume `db_data` |

---

## 5. Результат и выводы

### 5.1 Достигнута ли цель

Да. Система запускается одной командой, проходит все проверки, CI зелёный, образы в Docker Hub, тег v1.0.0.

### 5.2 Ограничения и риски

- Нет аутентификации (учебный проект).
- Платёжный сервис имитирован (notify-service).
- Локальный запуск, не production.

### 5.3 Чему научились

Git-процесс (ветки, PR, конфликт), Docker/Compose, nginx, Spring Boot, PostgreSQL, Redis, CI, DevSecOps-чек-лист, оформление портфолио.

### 5.4 Развитие

Аутентификация (JWT), реальный платёжный сервис, Kubernetes, мониторинг.

---

## Список источников

1. Docker Docs. Docker Compose. — URL: https://docs.docker.com/compose/ (дата обращения: 17.12.2026).
2. nginx documentation. Module ngx_http_limit_req_module. — URL: https://nginx.org/en/docs/http/ngx_http_limit_req_module.html (дата обращения: 17.12.2026).
3. OWASP Top 10:2021. — URL: https://owasp.org/Top10/ (дата обращения: 17.12.2026).
4. Spring Boot Reference Documentation. — URL: https://docs.spring.io/spring-boot/ (дата обращения: 17.12.2026).
5. PostgreSQL Documentation. — URL: https://www.postgresql.org/docs/16/ (дата обращения: 17.12.2026).
6. Redis Documentation. — URL: https://redis.io/docs/ (дата обращения: 17.12.2026).

---

## Реестр доказательств

| № | Материал | Где находится | Что подтверждает |
|---|---|---|---|
| 1 | Репозиторий | github.com/002VOID200/mamaev-devsecops-system | Код, Dockerfile, compose, nginx |
| 2 | История и ветки | Insights → Network | Git-процесс, Pull Request |
| 3 | Тег релиза | Tags: v1.0.0 | Выпуск версии |
| 4 | Образы | hub.docker.com/u/002void200 | Публикация, тег 1.0 |
| 5 | Схемы C4 | docs/architecture.md | Архитектура |
| 6 | Отчёт со скриншотами | portfolio/Otchet_Mamaev.pdf | Проверки этапов 0–15 |
| 7 | CI | Actions | Автоматическая сборка |

---

## Приложение А. Профиль специальности и бизнес-роль

Специальность 09.02.07 «Информационные системы и программирование». Бизнес-роль: backend-разработчик / DevOps-инженер.

## Приложение Б. Схема C4 Component и путь запроса

См. `docs/architecture.md`.

## Приложение В. Фрагмент docker-compose.yml

См. `docker-compose.yml` в репозитории.

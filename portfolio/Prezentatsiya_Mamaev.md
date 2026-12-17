# Слайд 1. Титульный
Платная парковка: система из трёх сервисов за API Gateway
Мамаев Исмаил Исламович, ЗП2.24, 3 курс
3203.ВДО.F260 Введение в DevSecOps
Махачкала, 2026

# Слайд 2. Структура
Введение → Анализ → Решение → Разработка → Проверка → Выводы → Источники → Приложения

# Слайд 3. Введение
Проблема: ручной учёт стоянок, нет статуса и уведомлений
Цель: система из трёх сервисов за API Gateway
Задачи: анализ, C4, три сервиса, gateway, compose, проверки, CI, портфолио

# Слайд 4. Анализ и решение
Вывод: микросервисы + PostgreSQL + Redis
Решение: motorists-service, parking-sessions-service ×2, notify-service, gateway, db, redis
Схема C4 Container

# Слайд 5. Разработка
Git-процесс (main/develop/feature, PR)
HTTP-проверка автовладельца
Кэш Redis (MISS → HIT)
Dockerfile: двухэтапная сборка, не root
Сети frontend/backend (internal)
Docker Hub + GitHub Actions CI
Лента этапов: Git → Linux → Docker → Compose → Gateway → C4 → CI → DevSecOps → Портфолио

# Слайд 6. Результаты проверки
7 контейнеров Up/healthy
CRUD 200
Кэш MISS → HIT
429 rate limit
404 на чужие адреса
X-Upstream: 2 IP
Данные сохраняются после down/up
Скриншот-доказательство

# Слайд 7. Заключение
Цель достигнута
Ценность: единая точка входа, кэш, уведомления, безопасность
Ограничения: нет аутентификации, локальный запуск
Развитие: JWT, реальный платёжный сервис, Kubernetes

# Слайд 8. Источники
Docker Docs, nginx docs, OWASP Top 10, Spring Boot, PostgreSQL, Redis

# Слайд 9. Приложения
Репозиторий: github.com/002VOID200/mamaev-devsecops-system
Docker Hub: hub.docker.com/u/002void200
CI: Actions
docs/architecture.md

# Слайд 10. Финал
Спасибо за внимание!

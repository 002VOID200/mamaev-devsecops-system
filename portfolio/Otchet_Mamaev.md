# Отчёт со скриншотами этапов 0–15

Студент: Мамаев Исмаил Исламович
Группа: ЗП2.24
Тема: Платная парковка
GitHub: https://github.com/002VOID200/mamaev-devsecops-system
Docker Hub: https://hub.docker.com/u/002void200

## Этап 0. Окружение
Скриншот: docker --version, docker compose version, git --version, Hello from Docker!

## Этап 1. Git
Скриншот: git branch -a, страница репозитория

## Этап 2. Структура и .env
Скриншот: find, права -rw------- у .env, git status без .env

## Этап 3. notify-service
Скриншот: docker build, docker run, curl, лог NOTIFICATION

## Этап 4–5. motorists-service и parking-sessions-service
Скриншот: сборка, логи

## Этап 6. API Gateway
Скриншот: nginx.conf, 404, 429

## Этап 7. docker-compose.yml
Скриншот: docker compose ps — 7 контейнеров

## Этап 8. Проверки
Скриншот: сценарий, CACHE MISS → HIT, 429, 404, X-Upstream, down/up

## Этап 9. check.sh
Скриншот: ./scripts/check.sh — ALL CHECKS PASSED

## Этап 10. Docker Hub
Скриншот: три образа с тегом 1.0

## Этап 11. CI
Скриншот: Actions — зелёная сборка

## Этап 12. C4
Скриншот: docs/architecture.md

## Этап 13. Безопасность
Скриншот: docs/security-checklist.md, git log -p | grep -i password

## Этап 14. Конфликт и v1.0.0
Скриншот: git-conflict.md, тег v1.0.0

## Этап 15. README
Скриншот: README.md

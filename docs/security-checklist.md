# Чек-лист безопасности (DevSecOps)

- [x] `.env` в `.gitignore`, права 600 (`chmod 600 .env`)
- [x] Пароли только в `.env`, не в коде и не в `docker-compose.yml`
- [x] `.env.example` без секретов
- [x] Dockerfile: двухэтапная сборка, `USER appuser` (не root)
- [x] `server_tokens off` в nginx
- [x] `backend` network `internal: true` — сервисы не имеют прямого выхода в интернет
- [x] Наружу открыт только gateway:8080
- [x] Rate limit 429 в nginx
- [x] 404 на чужие адреса
- [x] Проверка секретов в истории git: `git log -p | grep -i password` — пусто
- [x] `.dockerignore` в каждом сервисе (target/, *.log, .git)

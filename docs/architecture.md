# Архитектура системы «Платная парковка»

## C4 Context

C4Context
    title System Context — Платная парковка
    Person(motorist, "Автовладелец", "Оставляет заявки на стоянку")
    System(parking, "Система «Платная парковка»", "Учёт стоянок и оплаты")
    System_Ext(payment, "Платёжный сервис (имитация)", "Уведомления об оплате")
    Rel(motorist, parking, "Оставляет заявку через API")
    Rel(parking, payment, "Отправляет уведомления")

## C4 Container

C4Container
    title Container — Платная парковка
    Person(motorist, "Автовладелец")
    Container(gateway, "API Gateway", "nginx", "Единая точка входа")
    Container(motorists, "motorists-service", "Spring Boot", "Справочник автовладельцев")
    Container(sessions, "parking-sessions-service", "Spring Boot", "Стоянки, кэш Redis")
    Container(sessions2, "parking-sessions-service-2", "Spring Boot", "Вторая копия")
    Container(notify, "notify-service", "Spring Boot", "Уведомления в лог")
    ContainerDb(db, "PostgreSQL", "PostgreSQL 16", "Данные")
    ContainerDb(redis, "Redis", "Redis 7", "Кэш")
    Rel(motorist, gateway, "HTTP :8080")
    Rel(gateway, motorists, "/api/motorists")
    Rel(gateway, sessions, "/api/parking-sessions")
    Rel(gateway, sessions2, "/api/parking-sessions")
    Rel(gateway, notify, "/api/notifications")
    Rel(sessions, motorists, "HTTP проверка")
    Rel(sessions, notify, "HTTP уведомление")
    Rel(motorists, db, "JDBC")
    Rel(sessions, db, "JDBC")
    Rel(sessions, redis, "кэш")

## C4 Component

C4Component
    title Component — parking-sessions-service
    Container(gateway, "API Gateway", "nginx")
    ContainerDb(db, "PostgreSQL", "PostgreSQL 16")
    ContainerDb(redis, "Redis", "Redis 7")
    Container(motorists, "motorists-service", "Spring Boot")
    Container(notify, "notify-service", "Spring Boot")
    Component(controller, "ParkingSessionController", "Spring MVC", "REST /api/parking-sessions")
    Component(repo, "ParkingSessionRepository", "Spring Data JPA", "CRUD parking_sessions")
    Component(redisConfig, "RedisConfig", "Spring", "RedisTemplate")
    Component(entity, "ParkingSession", "JPA Entity", "Таблица parking_sessions")
    Rel(gateway, controller, "HTTP")
    Rel(controller, repo, "save/findAll")
    Rel(controller, redisConfig, "кэш")
    Rel(controller, motorists, "HTTP проверка")
    Rel(controller, notify, "HTTP уведомление")
    Rel(repo, entity, "JPA")
    Rel(repo, db, "JDBC")
    Rel(redisConfig, redis, "RESP")

## Путь запроса

Автовладелец -> Gateway :8080 -> POST /api/parking-sessions -> parking-sessions-service -> проверка автовладельца в motorists-service -> INSERT в PostgreSQL -> удаление кэша Redis -> уведомление в notify-service -> 200 OK

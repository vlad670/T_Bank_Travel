# Архитектура T-Travel Split

## 1. Общая схема

- **Mobile (Flutter)**: Offline-first клиент с локальной БД (Drift / SQLite) и очередью отложенных мутаций (`OfflineQueue`).
- **Backend (FastAPI + PostgreSQL)**: REST API + WebSocket-уведомления в реальном времени, middleware идемпотентности для безопасных ретраев.
- **MinIO (S3-совместимое хранилище)**: Хранение фотографий чеков.

## 2. Схема базы данных (ERD)

```mermaid
erDiagram
    USERS ||--o{ TRIP_MEMBERS : participates
    TRIPS ||--o{ TRIP_MEMBERS : has
    TRIPS ||--o{ EXPENSES : contains
    TRIPS ||--o{ PLAN_ITEMS : schedules
    USERS ||--o{ EXPENSES : pays
    EXPENSES ||--o{ EXPENSE_SPLITS : divides
    USERS ||--o{ EXPENSE_SPLITS : owes
    EXPENSES ||--o{ DISPUTES : challenges
    USERS ||--o{ DISPUTES : opens
```

### Основные сущности

- `users`: `id (UUID)`, `email`, `full_name`, `hashed_password`, `created_at`
- `trips`: `id (UUID)`, `title`, `currency`, `invite_code`, `start_date`, `end_date`, `created_at`
- `trip_members`: `trip_id`, `user_id`, `role (owner | member)`
- `expenses`: `id (UUID)`, `trip_id`, `paid_by_id`, `title`, `amount`, `currency`, `receipt_url`, `status (active | disputed | resolved)`, `created_at`
- `expense_splits`: `id (UUID)`, `expense_id`, `user_id`, `amount`
- `disputes`: `id (UUID)`, `expense_id`, `opened_by_id`, `reason`, `status (open | accepted | rejected)`, `resolved_at`
- `plan_items`: `id (UUID)`, `trip_id`, `title`, `description`, `day_number`, `scheduled_at`
- `idempotency_keys`: `key (UUID)`, `method`, `path`, `status_code`, `response_body`, `created_at`

## 3. Офлайн-синхронизация и идемпотентность

1. При отсутствии сети мобильный клиент сохраняет созданный расход/элемент плана в локальную таблицу Drift и добавляет операцию в `OfflineQueue` с уникальным `client_mutation_id` (UUID v4).
2. При восстановлении соединения воркер последовательно отправляет запросы из очереди, передавая `Idempotency-Key: <client_mutation_id>` в HTTP-заголовке.
3. Backend middleware (`IdempotencyMiddleware`) проверяет наличие ключа в таблице `idempotency_keys`:
   - Если ключ уже обработан, возвращает сохранённый ответ без повторного создания записи.
   - Если ключ новый, выполняет запрос и атомарно сохраняет результат.
4. После успешного ответа сервер рассылает событие в WebSocket-комнату поездки (`/ws/trips/{trip_id}`), чтобы остальные участники мгновенно получили обновление.

## 4. Алгоритм минимизации долгов

1. Для каждого участника вычисляется чистый баланс: `net = paid_total - owed_total`.
2. Участники делятся на кредиторов (`net > 0`) и должников (`net < 0`).
3. Жадный алгоритм сопоставляет максимального должника с максимальным кредитором, минимизируя количество переводов до `O(N)`.

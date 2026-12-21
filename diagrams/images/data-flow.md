
```mermaid
sequenceDiagram
    actor User as Пользователь
    participant Telegram as Telegram Bot API
    participant Main as Main.py
    participant BB as BB.py
    participant SQL as MS SQL Server

    User->>Telegram: Взаимодействие с ботом
    Telegram->>Main: Передача сообщения
    Main->>Main: Проверка доступа
    Main-->>Telegram: Отображение списка объектов
    Telegram-->>User: Inline-кнопки объектов

    User->>Telegram: Выбор объекта
    Telegram->>Main: Callback с выбранным объектом

    Main->>BB: get_data(name)
    BB->>SQL: Подключение к БД
    BB->>SQL: SQL-запрос с параметром name
    SQL-->>BB: Актуальные значения параметров

    BB->>BB: Обработка значений и формирование отчёта
    BB-->>Main: Текстовый отчёт
    Main->>Telegram: Отправка отчёта
    Telegram-->>User: Отображение отчёта
```
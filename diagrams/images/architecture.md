
```mermaid
flowchart TB
    User["Пользователь"]
    Telegram["Telegram Bot API"]

    subgraph Application["Python-приложение"]
        Main["Main.py<br/>Основная логика бота"]
        BB["BB.py<br/>Работа с MS SQL Server"]
        Config["Config.py<br/>Параметры конфигурации"]
    end

    subgraph Database["MS SQL Server"]
        Source["Основная таблица<br/>технологических данных"]
        Trigger["Триггер AFTER INSERT"]
        Current["Таблица актуальных<br/>значений для бота"]
    end

    User <-->|"Сообщения и кнопки"| Telegram
    Telegram <-->|"Обмен сообщениями"| Main

    Main -->|"Параметры подключения"| Config
    BB -->|"Параметры подключения"| Config
    Main -->|"Вызов get_data()"| BB

    BB <-->|"SQL-запрос"| Current

    Source -->|"Добавление измерений"| Trigger
    Trigger -->|"Обновление значений"| Current
```
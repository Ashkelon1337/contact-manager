# Contact Manager API

Простое API для управления контактами (телефонная книга).

## 🛠 Технологии
- FastAPI
- SQLAlchemy 2.0 (асинхронный)
- SQLite
- Pydantic

## 📋 Функционал
- ✅ Создание контакта
- ✅ Просмотр всех контактов
- ✅ Просмотр одного контакта
- ✅ Полное обновление контакта
- ✅ Отметка "избранное"
- ✅ Удаление контакта
- ✅ Поиск по имени

## 🚀 Установка и запуск

### 1. Клонировать репозиторий
    git clone https://github.com/Ashkelon1337/contact-manager.git
    cd contact-manager
### 2. Создать виртуальное окружение
    Windows
    python -m venv venv
    venv\Scripts\activate

    Linux/Mac
    python3 -m venv venv
    source venv/bin/activate
### 3. Установить зависимости
    pip install -r requirements.txt
### 4. Запустить сервер
    python main.py
### 5. Открыть документацию
    http://127.0.0.1:8000/docs
# 📚 Эндпоинты
## POST	
    /contacts	Создать контакт
## GET	
    /contacts	Все контакты
## GET
    /contacts/{id}	Контакт по ID
## PUT	
    /contacts/{id}	Полное обновление
## PATCH
    /contacts/{id}/favorite	Переключить избранное
## DELETE	
    /contacts/{id}	Удалить контакт
## GET
    /contacts/search/?q=текст	Поиск по имени
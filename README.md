# 📚 Lohuti Library

Веб-приложение на Django для управления и каталогизации библиотечного фонда.

## ✨ Особенности
- 📖 Каталогизация книг, авторов и категорий
- 🔍 Удобный поиск и фильтрация
- 🖼️ Поддержка загрузки обложек и медиафайлов
- 🛡️ Полноценная админ-панель Django
- 🌍 Интерфейс на русском языке (`ru-RU`)
- 🕰️ Часовой пояс `Asia/Dushanbe`

## 🛠 Стек технологий
- **Backend:** Python 3, Django
- **Database:** SQLite (по умолчанию)
- **Frontend:** Django Templates, HTML5,
- **Дополнительно:** Django Admin, Static/Media management

## 📦 Установка и запуск

1. **Клонируйте репозиторий**
   ```bash
   git clone https://github.com/your-username/lohuti-library.git
   cd lohuti-library
   ```

2. **Создайте виртуальное окружение и установите зависимости**
   ```bash
   python -m venv venv
   source venv/bin/activate  # Linux/macOS
   # venv\Scripts\activate   # Windows
   pip install -r requirements.txt
   ```

3. **Настройте переменные окружения** (рекомендуется)
   Создайте файл `.env` в корне проекта:
   ```env
   SECRET_KEY=ваш_секретный_ключ
   DEBUG=True
   ```

4. **Примените миграции и создайте администратора**
   
   python manage.py migrate
   python manage.py createsuperuser
   ```

5. **Запустите сервер разработки**
    
   python manage.py runserver
   ```
   🌐 Сайт: `http://127.0.0.1:8000/`  
   🔐 Админка: `http://127.0.0.1:8000/admin/`

## 📁 Структура проекта
```
lohuti_library/
├── library/              # Основное приложение
├── templates/            # HTML-шаблоны
├── static/               # Статические файлы (CSS, JS, img)
├── media/                # Загруженные пользователем файлы
├── lohuti_library/       # Настройки проекта (settings, urls, wsgi)
├── manage.py             # Утилита управления Django
└── db.sqlite3            # База данных (создается автоматически)
```
 n

## 📄 Лицензия
Проект распространяется под лицензией [MIT](LICENSE).

 
```
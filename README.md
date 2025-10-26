# 📝 Packt Todo Application (FastAPI + Jinja2 + Bootstrap)

Простий приклад веб-застосунку для керування списком справ (**Todo App**), створений на **FastAPI** з використанням **Jinja2 шаблонів** і **Bootstrap** для стилізації.

---

## 🚀 Можливості

- ➕ Додавання нових завдань (Todo)
- 📋 Перегляд усіх створених завдань
- ✅ Автоматичне перенаправлення після додавання (щоб уникнути дублювання)
- 💅 Центрований інтерфейс із сучасним дизайном (Bootstrap 4)
- ⚡ Легка структура, підходить для навчання FastAPI + Jinja2

---

## 🧩 Структура проєкту

```
📦 packt_todo_app
├── main.py
├── model.py
├── templates/
│   ├── home.html
│   └── todo.html
├── static/          # (опціонально для стилів)
└── README.md
```

---

## 🏗️ Встановлення та запуск

1. **Клонувати репозиторій**
   ```bash
   git clone https://github.com/your-username/packt-todo-app.git
   cd packt-todo-app
   ```

2. **Створити віртуальне середовище**
   ```bash
   python -m venv venv
   source venv/bin/activate   # або venv\Scripts\activate на Windows
   ```

3. **Встановити залежності**
   ```bash
   pip install fastapi uvicorn jinja2
   ```

4. **Запустити сервер**
   ```bash
   uvicorn main:app --reload
   ```

5. **Відкрити застосунок у браузері**
   ```
   http://127.0.0.1:8000
   ```

---

## 🧠 Як це працює

- `GET /` — показує головну сторінку з усіма завданнями.
- `POST /todo` — додає нове завдання і робить redirect на `/`.
- Дані зберігаються у простому списку Python (`todo_list`).

---

## 🖼️ Приклад інтерфейсу

![Todo App Screenshot](https://via.placeholder.com/800x400?text=Packt+Todo+Application)

---

## 🧰 Технології

- **Python 3.11+**
- **FastAPI**
- **Jinja2 Templates**
- **Bootstrap 4**
- **HTML5 / CSS3**

---

## 📄 Ліцензія

MIT License © 2025 — створено для навчальних цілей.

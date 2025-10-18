from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from datetime import timedelta
import sqlite3  # Добавляем явный импорт
import os

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///site.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["SECRET_KEY"] = "your-secret-key-change-in-production"
app.config["PERMANENT_SESSION_LIFETIME"] = timedelta(days=1)

def check_and_migrate_database():
    """Проверяет и обновляет структуру базы данных при необходимости"""
    db_path = "site.db"
    
    if not os.path.exists(db_path):
        return  # База создастся автоматически
        
    conn = None  # Определяем переменную заранее
    try:
        conn = sqlite3.connect(db_path)  # Теперь sqlite3 определен
        cursor = conn.cursor()
        
        # Проверяем существование столбца consultant_type
        cursor.execute("PRAGMA table_info(chat_history)")
        columns = [column[1] for column in cursor.fetchall()]
        
        if 'consultant_type' not in columns:
            print("Обнаружена устаревшая структура базы. Выполняем миграцию...")
            
            # Создаем временную таблицу с новой структурой
            cursor.execute("""
                CREATE TABLE chat_history_new (
                    id INTEGER PRIMARY KEY,
                    user_message TEXT NOT NULL,
                    llm_reply TEXT NOT NULL,
                    consultant_type VARCHAR(50) DEFAULT 'general',
                    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
                )
            """)
            
            # Копируем данные из старой таблицы
            cursor.execute("""
                INSERT INTO chat_history_new (id, user_message, llm_reply, timestamp)
                SELECT id, user_message, llm_reply, timestamp FROM chat_history
            """)
            
            # Удаляем старую таблицу и переименовываем новую
            cursor.execute("DROP TABLE chat_history")
            cursor.execute("ALTER TABLE chat_history_new RENAME TO chat_history")
            
            conn.commit()
            print("Миграция базы данных завершена успешно!")
            
    except sqlite3.Error as e:
        print(f"Ошибка миграции базы данных: {e}")
    finally:
        if conn:
            conn.close()

# Проверяем и мигрируем базу данных перед импортом моделей
check_and_migrate_database()

# Импортируем после создания app чтобы избежать циклических импортов
from models import db, ChatHistory, chat_with_llm, consultants, initialize_services
db.init_app(app)

@app.route("/")
def home():
    """Главная страница с описанием проекта и консультантов"""
    # Инициализируем сессию для хранения темы
    if 'theme' not in session:
        session['theme'] = 'ubuntu'  # Тема по умолчанию
        session.permanent = True
    
    # Используем демо-консультанта по умолчанию
    default_consultant = 'demo'
    
    # Получаем историю для выбранного консультанта
    chat_history = ChatHistory.query.filter_by(consultant_type=default_consultant).order_by(ChatHistory.timestamp.asc()).all()
    
    return render_template("index.html", 
                         chat_history=chat_history, 
                         consultants=consultants,
                         active_consultant=default_consultant,
                         current_theme=session['theme'])

@app.route("/consultant/<consultant_type>") ### не подтверждено
def consultant_chat(consultant_type):
    """Страница чата с конкретным консультантом"""
    if consultant_type not in consultants:
        # Если консультант не найден, перенаправляем на общего помощника
        return redirect(url_for('home'))
    
    # Получаем историю для выбранного консультанта
    chat_history = ChatHistory.query.filter_by(consultant_type=consultant_type).order_by(ChatHistory.timestamp.asc()).all()
    
    return render_template("index.html", 
                         chat_history=chat_history, 
                         consultants=consultants,
                         active_consultant=consultant_type,
                         current_theme=session.get('theme', 'ubuntu'))

@app.route("/chat", methods=["POST"])
def chat():
    """Обработка сообщений от пользователя"""
    data = request.get_json()
    user_message = data.get("message", "")
    consultant_type = data.get("consultant_type", "general")

    if not user_message:
        return jsonify({"reply": "Сообщение не может быть пустым"}), 400

    try:
        # Получаем ответ от AI
        llm_reply = chat_with_llm(user_message, consultant_type)
        
        # Сохраняем в историю с указанием типа консультанта
        new_entry = ChatHistory(
            user_message=user_message, 
            llm_reply=llm_reply, 
            consultant_type=consultant_type
        )
        db.session.add(new_entry)
        db.session.commit()
        
        return jsonify({"reply": llm_reply})
    
    except Exception as e:
        return jsonify({"reply": f"Произошла ошибка: {str(e)}"}), 500
    
'''@app.route("/clear_history", methods=["POST"])
def clear_history():
    """Очистка истории чата для конкретного консультанта"""
    data = request.get_json()                                                   # временно закоментирован из за ошибки
    consultant_type = data.get("consultant_type", "demo")  # По умолчанию demo
'''
@app.route("/history/<consultant_type>", methods=["GET"])
def get_history(consultant_type):
    """Получение истории сообщений для указанного консультанта"""
    chat_history = ChatHistory.query.filter_by(consultant_type=consultant_type).order_by(ChatHistory.timestamp.asc()).all()
    return jsonify([entry.to_dict() for entry in chat_history])

@app.route("/clear_history", methods=["POST"])
def clear_history():
    """Очистка истории чата для конкретного консультанта"""
    data = request.get_json()
    consultant_type = data.get("consultant_type", "general")
    
    try:
        # Удаляем записи только для указанного консультанта
        ChatHistory.query.filter_by(consultant_type=consultant_type).delete()
        db.session.commit()
        return jsonify({"success": True, "message": f"История для {consultant_type} очищена"})
    except Exception as e:
        return jsonify({"success": False, "message": f"Ошибка при очистке: {str(e)}"}), 500

@app.route("/change_theme/<theme_name>", methods=["POST"])
def change_theme(theme_name):
    """Смена темы оформления"""
    if theme_name in ['ubuntu', 'windows']:
        session['theme'] = theme_name
        return jsonify({"success": True, "theme": theme_name})
    return jsonify({"success": False, "message": "Неизвестная тема"})

@app.route("/get_theme", methods=["GET"])
def get_theme():
    """Получение текущей темы"""
    return jsonify({"theme": session.get('theme', 'ubuntu')})

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
        # Повторная инициализация сервисов на случай, если .env обновился
        initialize_services()
    app.run(debug=True)
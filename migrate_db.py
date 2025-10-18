"""
Скрипт для миграции базы данных - добавляет недостающий столбец consultant_type
"""
import sqlite3
import os
from datetime import datetime

def migrate_database():
    db_path = "site.db"
    
    if not os.path.exists(db_path):
        print("База данных не найдена. Создастся автоматически при запуске приложения.")
        return
    
    try:
        # Подключаемся к базе
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        # Проверяем существование столбца consultant_type
        cursor.execute("PRAGMA table_info(chat_history)")
        columns = [column[1] for column in cursor.fetchall()]
        
        if 'consultant_type' not in columns:
            print("Добавляем столбец consultant_type в таблицу chat_history...")
            
            # Добавляем новый столбец
            cursor.execute("ALTER TABLE chat_history ADD COLUMN consultant_type VARCHAR(50) DEFAULT 'general'")
            
            # Обновляем существующие записи
            cursor.execute("UPDATE chat_history SET consultant_type = 'general' WHERE consultant_type IS NULL")
            
            conn.commit()
            print("Миграция успешно завершена!")
        else:
            print("Структура базы данных уже актуальна.")
            
    except sqlite3.Error as e:
        print(f"Ошибка при миграции базы данных: {e}")
    finally:
        if conn:
            conn.close()

if __name__ == "__main__":
    migrate_database()
    print("Готово! Теперь можно запускать приложение.")
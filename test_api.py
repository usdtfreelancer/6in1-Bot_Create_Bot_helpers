"""
Тестовый скрипт для проверки API ключей
"""
import dotenv
import os

def test_environment():
    """Проверка загрузки переменных окружения"""
    print("=== ПРОВЕРКА ПЕРЕМЕННЫХ ОКРУЖЕНИЯ ===")
    
    try:
        env = dotenv.dotenv_values(".env")
        mistral_key = env.get("MISTRAL_API_KEY", "")
        yandex_key = env.get("YA_API_KEY", "")
        yandex_folder = env.get("YA_FOLDER_ID", "")
        
        print(f"MISTRAL_API_KEY: {'✓ Установлен' if mistral_key else '✗ Отсутствует'}")
        print(f"YA_API_KEY: {'✓ Установлен' if yandex_key else '✗ Отсутствует'}")
        print(f"YA_FOLDER_ID: {'✓ Установлен' if yandex_folder else '✗ Отсутствует'}")
        print(f"AI_PROVIDER: {env.get('AI_PROVIDER', 'MISTRAL')}")
        
        if mistral_key:
            print(f"Mistral ключ (первые 10 символов): {mistral_key[:10]}...")
            
    except Exception as e:
        print(f"Ошибка при загрузке .env: {e}")

def test_mistral():
    """Тестирование Mistral API"""
    print("\n=== ТЕСТ MISTRAL API ===")
    
    try:
        from mistralai import Mistral
        env = dotenv.dotenv_values(".env")
        mistral_key = env.get("MISTRAL_API_KEY", "")
        
        if not mistral_key:
            print("✗ MISTRAL_API_KEY не установлен")
            return
            
        client = Mistral(api_key=mistral_key)
        print("✓ Клиент Mistral создан успешно")
        
        # Простой тестовый запрос
        chat_response = client.chat.complete(
            model="mistral-small-latest",
            messages=[{"role": "user", "content": "Привет! Ответь коротко: тест связи."}],
            max_tokens=10
        )
        
        print(f"✓ API отвечает: {chat_response.choices[0].message.content}")
        
    except ImportError:
        print("✗ Библиотека mistralai не установлена")
    except Exception as e:
        print(f"✗ Ошибка Mistral API: {e}")

if __name__ == "__main__":
    test_environment()
    test_mistral()
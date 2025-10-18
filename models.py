from flask_sqlalchemy import SQLAlchemy
import openai
import dotenv
import logging
import requests # Импортируем requests для работы с API
import json # Импортируем json для работы с JSON
import os # Импортируем os для работы с переменными окружения

# Настройка логгирования
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')  # Изменили на INFO для отладки
logger = logging.getLogger(__name__)

# Загружаем переменные окружения из файла .env
try:
    env = dotenv.dotenv_values(".env")
    # Yandex Cloud API ключи
    YA_API_KEY = env.get("YA_API_KEY", "")
    YA_FOLDER_ID = env.get("YA_FOLDER_ID", "")
    # Mistral AI API ключ
    MISTRAL_API_KEY = env.get("MISTRAL_API_KEY", "")
    # Ollama настройки
    OLLAMA_BASE_URL = env.get("OLLAMA_BASE_URL", "http://localhost:11434")
    OLLAMA_MODEL = env.get("OLLAMA_MODEL", "llama3")
    
    # Логируем загруженные ключи (без значений для безопасности)
    logger.info(f"YA_API_KEY loaded: {bool(YA_API_KEY)}")
    logger.info(f"YA_FOLDER_ID loaded: {bool(YA_FOLDER_ID)}")
    logger.info(f"MISTRAL_API_KEY loaded: {bool(MISTRAL_API_KEY)}")
    
except FileNotFoundError:
    logger.warning("Файл .env не найден. Используются значения по умолчанию.")
    env = {}
except Exception as e:
    logger.error(f"Ошибка при загрузке .env: {e}")
    env = {}

# Инициализируем SQLAlchemy для работы с базой данных через Flask
db = SQLAlchemy()

class ChatHistory(db.Model):
    """
    Модель SQLAlchemy для хранения истории общения пользователя с LLM.
    """
    id = db.Column(db.Integer, primary_key=True)
    user_message = db.Column(db.Text, nullable=False)
    llm_reply = db.Column(db.Text, nullable=False)
    consultant_type = db.Column(db.String(50), nullable=False, default='general')
    timestamp = db.Column(db.DateTime, server_default=db.func.now())

    def to_dict(self):
        """Конвертирует запись в словарь для JSON ответа"""
        return {
            'id': self.id,
            'user_message': self.user_message,
            'llm_reply': self.llm_reply,
            'consultant_type': self.consultant_type,
            'timestamp': self.timestamp.isoformat() if self.timestamp else None
        }

class LMStudioService:
    """
    Класс для взаимодействия с локальным LM Studio API.
    Совместим с OpenAI API.
    """
    def __init__(self, prompt_file, base_url=None, model=None):
        try:
            with open(prompt_file, 'r', encoding='utf-8') as f:
                self.sys_prompt = f.read()
            logger.info(f"Промпт загружен из {prompt_file}")
        except FileNotFoundError:
            logger.warning(f"Файл промпта {prompt_file} не найден. Используется промпт по умолчанию.")
            self.sys_prompt = "Ты - полезный AI ассистент. Отвечай на вопросы вежливо и информативно но, без воды."
            
        self.base_url = base_url or env.get("LM_STUDIO_BASE_URL", "http://localhost:1234")
        self.model = model or env.get("LM_STUDIO_MODEL", "unknown")
        logger.info(f"LM Studio сервис инициализирован: {self.base_url}, модель: {self.model}")

    def chat(self, message):
        try:
            import openai
            # Настраиваем клиент для LM Studio
            client = openai.OpenAI(
                base_url=f"{self.base_url}/v1",
                api_key="not-needed"  # LM Studio не требует ключ
            )
            
            response = client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": self.sys_prompt},
                    {"role": "user", "content": message},
                ],
                temperature=0.7,
                max_tokens=1024,
            )
            return response.choices[0].message.content
        except Exception as e:
            logger.error(f"Ошибка LM Studio: {str(e)}")
            return f"Ошибка при обращении к LM Studio: {str(e)}"
class LLMService:

    
    """
    Класс для взаимодействия с Yandex GPT API.
    """
    def __init__(self, prompt_file):
        # Читаем системный промпт из файла
        try:
            with open(prompt_file, 'r', encoding='utf-8') as f:
                self.sys_prompt = f.read()
            logger.info(f"Промпт загружен из {prompt_file}")
        except FileNotFoundError:
            logger.warning(f"Файл промпта {prompt_file} не найден. Используется промпт по умолчанию.")
            self.sys_prompt = "Ты - полезный AI ассистент. Отвечай на вопросы вежливо и информативно."
                
        try:
            # Создаём клиента OpenAI для Yandex LLM API
            self.client = openai.OpenAI(
                api_key=YA_API_KEY,
                base_url="https://llm.api.cloud.yandex.net/v1",
            )
            self.model = f"gpt://{YA_FOLDER_ID}/yandexgpt-lite"
            logger.info("Yandex GPT сервис инициализирован успешно")
        except Exception as e:
            logger.error(f"Ошибка при инициализации Yandex GPT: {str(e)}")
            self.client = None

    def chat(self, message):
        if not self.client:
            return "Yandex GPT сервис недоступен. Проверьте настройки API."
            
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": self.sys_prompt},
                    {"role": "user", "content": message},
                ],
                temperature=0.7,
                max_tokens=1024,
            )
            return response.choices[0].message.content
        except Exception as e:
            logger.error(f"Ошибка Yandex GPT: {str(e)}")
            return f"Ошибка при обращении к Yandex GPT: {str(e)}"

class MistralService:
    """
    Класс для взаимодействия с Mistral AI API.
    """
    def __init__(self, prompt_file):
        try:
            with open(prompt_file, 'r', encoding='utf-8') as f:
                self.sys_prompt = f.read()
            logger.info(f"Промпт загружен из {prompt_file}")
        except FileNotFoundError:
            logger.warning(f"Файл промпта {prompt_file} не найден. Используется промпт по умолчанию.")
            self.sys_prompt = "Ты - полезный AI ассистент. Отвечай на вопросы вежливо и информативно."
        
        try:
            # Инициализация клиента Mistral AI
            from mistralai import Mistral
            logger.info(f"Попытка инициализации Mistral с ключом: {MISTRAL_API_KEY[:10]}...")  # Логируем только начало ключа
            
            if not MISTRAL_API_KEY:
                raise ValueError("MISTRAL_API_KEY не установлен")
                
            self.client = Mistral(api_key=MISTRAL_API_KEY)
            self.model = "mistral-small-latest"
            logger.info("Mistral AI сервис инициализирован успешно")
        except ImportError as e:
            logger.error(f"Библиотека mistralai не установлена: {e}")
            self.client = None
        except Exception as e:
            logger.error(f"Ошибка при инициализации Mistral AI: {str(e)}")
            self.client = None

    def chat(self, message):
        if not self.client:
            return "Mistral AI сервис недоступен. Проверьте настройки API."
            
        try:
            chat_response = self.client.chat.complete(
                model=self.model,
                messages=[
                    {"role": "system", "content": self.sys_prompt},
                    {"role": "user", "content": message},
                ],
                temperature=0.7,
                max_tokens=1024,
            )
            return chat_response.choices[0].message.content
        except Exception as e:
            logger.error(f"Ошибка Mistral AI: {str(e)}")
            return f"Ошибка при обращении к Mistral AI: {str(e)}"

class OllamaService:
    """
    Класс для взаимодействия с локальным Ollama API.
    Резервный вариант для локальной работы без интернета.
    """
    def __init__(self, prompt_file, base_url=OLLAMA_BASE_URL, model=OLLAMA_MODEL):
        try:
            with open(prompt_file, 'r', encoding='utf-8') as f:
                self.sys_prompt = f.read()
            logger.info(f"Промпт загружен из {prompt_file}")
        except FileNotFoundError:
            logger.warning(f"Файл промпта {prompt_file} не найден. Используется промпт по умолчанию.")
            self.sys_prompt = "Ты - полезный AI ассистент. Отвечай на вопросы вежливо и информативно."
            
        self.base_url = base_url
        self.model = model
        logger.info(f"Ollama сервис инициализирован: {base_url}, модель: {model}")

    def chat(self, message):
        try:
            messages = [
                {"role": "system", "content": self.sys_prompt},
                {"role": "user", "content": message}
            ]
            payload = {
                "model": self.model,
                "messages": messages,
                "stream": False
            }
            response = requests.post(f"{self.base_url}/api/chat", json=payload, timeout=60)
            response.raise_for_status()
            data = response.json()
            return data["message"]["content"]
        except Exception as e:
            logger.error(f"Ошибка Ollama: {str(e)}")
            return f"Ошибка при обращении к локальной модели Ollama: {str(e)}"

class FallbackService:
    """
    Заглушка для случаев, когда все API недоступны.
    """
    def __init__(self, prompt_file):
        try:
            with open(prompt_file, 'r', encoding='utf-8') as f:
                self.sys_prompt = f.read()
        except FileNotFoundError:
            self.sys_prompt = "Ты - полезный AI ассистент. Отвечай на вопросы вежливо и информативно."
        logger.warning("Используется FallbackService - все API недоступны")

    def chat(self, message):
        return f"Все AI сервисы временно недоступны. Ваш вопрос: '{message}'. Проверьте настройки API в файле .env"

# Инициализация сервисов для разных консультантов
consultants = {
    'demo': {
        'service': None,
        'prompt_file': 'prompts/prompt_0_Demo_Consultant_prodavec.txt',
        'name': '👋 Демо-консультант',
        'description': 'Пробная консультация по продажам. Я предложу Вам только самое полезное и необходимое.'
    },
    'dev_bots': {
        'service': None,
        'prompt_file': 'prompts/prompt_1_Dev_BotsAI.txt',
        'name': '🤖 Разработчик ботов',
        'description': 'Помощь в создании чат-ботов любой сложности'
    },
    'n8n_automation': {
        'service': None, 
        'prompt_file': 'prompts/prompt_2_creator_N8N.txt',
        'name': '⚡ N8N Автоматизация',
        'description': 'Создание автоматизаций и виртуальных агентов'
    },
    'telegram_bots': {
        'service': None,
        'prompt_file': 'prompts/prompt_3_Telegram.txt', 
        'name': '📱 Telegram боты',
        'description': 'Разработка ботов для Telegram на Python'
    },
    'flask_web': {
        'service': None,
        'prompt_file': 'prompts/prompt_4_HTMLapp.txt',
        'name': '🌐 Flask Веб-разработка', 
        'description': 'Создание веб-приложений с интеграцией ИИ'
    },
    'consultant': {
        'service': None,
        'prompt_file': 'prompts/prompt_5_Bot_choise_&_Role.txt',
        'name': '💼 Консультант по внедрению',
        'description': 'Подбор оптимальных решений для бизнеса'
    },
    'vscode_helper': {
        'service': None,
        'prompt_file': 'prompts/prompt_6_settings_VScode_helper.txt',
        'name': '🔧 VS Code Помощник',
        'description': 'Настройка и решение проблем в VS Code'
    }
}

# Выбор активного AI провайдера по умолчанию
AI_PROVIDER = env.get("AI_PROVIDER", "MISTRAL")
logger.info(f"Выбран AI провайдер: {AI_PROVIDER}")

def initialize_services():
    """
    Инициализация сервисов для всех консультантов.
    Автоматически выбирает доступный AI провайдер.
    """
    global AI_PROVIDER
    
    available_providers = []
    
    # Проверяем доступность Mistral
    if MISTRAL_API_KEY:
        try:
            from mistralai import Mistral
            test_client = Mistral(api_key=MISTRAL_API_KEY)
            # Проверяем доступность API
            models = test_client.models.list()
            available_providers.append("MISTRAL")
            logger.info("Mistral AI доступен")
        except Exception as e:
            logger.warning(f"Mistral AI недоступен: {e}")
    
    # Проверяем доступность Yandex
    if YA_API_KEY and YA_FOLDER_ID:
        try:
            test_client = openai.OpenAI(
                api_key=YA_API_KEY,
                base_url="https://llm.api.cloud.yandex.net/v1",
            )
            # Тестовый запрос
            test_client.models.list()
            available_providers.append("YANDEX")
            logger.info("Yandex GPT доступен")
        except Exception:
            logger.warning("Yandex GPT недоступен")
    
    # Проверяем доступность LM Studio
    LM_STUDIO_BASE_URL = env.get("LM_STUDIO_BASE_URL", "http://localhost:1234")
    LM_STUDIO_MODEL = env.get("LM_STUDIO_MODEL", "")
    if LM_STUDIO_BASE_URL and LM_STUDIO_MODEL:
        try:
            import requests
            # Проверяем доступность сервера
            response = requests.get(f"{LM_STUDIO_BASE_URL}/v1/models", timeout=5)
            if response.status_code == 200:
                available_providers.append("LM_STUDIO")
                logger.info("LM Studio доступен")
        except Exception as e:
            logger.warning(f"LM Studio недоступен: {e}")
            
    # Ollama всегда доступен как резервный
    available_providers.append("OLLAMA")
    
    logger.info(f"Доступные провайдеры: {available_providers}")
    
    # Выбираем провайдер в порядке приоритета
    if AI_PROVIDER in available_providers:
        selected_provider = AI_PROVIDER
    elif available_providers:
        selected_provider = available_providers[0]
    else:
        selected_provider = "FALLBACK"
    
    logger.info(f"Используется провайдер: {selected_provider}")
    
    for consultant_id, config in consultants.items():
        try:
            if selected_provider == "MISTRAL":
                config['service'] = MistralService(config['prompt_file'])
                logger.info(f"Инициализирован Mistral для {consultant_id}")
            elif selected_provider == "YANDEX":
                config['service'] = LLMService(config['prompt_file'])
                logger.info(f"Инициализирован Yandex GPT для {consultant_id}")
            elif selected_provider == "OLLAMA":
                config['service'] = OllamaService(config['prompt_file'])
                logger.info(f"Инициализирован Ollama для {consultant_id}")
            else:
                config['service'] = FallbackService(config['prompt_file'])
                logger.info(f"Инициализирован Fallback для {consultant_id}")
                
        except Exception as e:
            logger.error(f"Ошибка инициализации сервиса для {consultant_id}: {e}")
            # Используем заглушку как запасной вариант
            config['service'] = FallbackService(config['prompt_file'])

# Инициализируем сервисы при импорте
initialize_services()

def chat_with_llm(user_message, consultant_type='general'):
    """
    Основная функция для общения с выбранным консультантом.
    """
    if consultant_type not in consultants:
        consultant_type = 'general'
    
    consultant = consultants[consultant_type]
    
    if not consultant['service']:
        return "Сервис временно недоступен. Попробуйте позже."
    
    try:
        response = consultant['service'].chat(user_message)
        return response
    except Exception as e:
        logger.error(f"Ошибка в chat_with_llm: {e}")
        return "Произошла ошибка при обработке запроса. Попробуйте еще раз."
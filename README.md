# Flask LLM Educational Platform

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-2.3.3-green.svg)
![AI](https://img.shields.io/badge/AI-Multi--Model-orange.svg)

Образовательная платформа с AI-консультантами для помощи в разработке программного обеспечения и автоматизации процессов.

## 📋 Содержание

- [О проекте](#о-проекте)
- [🛠 Технологии](#-технологии)
- [🚀 Быстрый старт](#-быстрый-старт)
- [👥 AI Консультанты](#-ai-консультанты)
- [🤖 AI Провайдеры](#-ai-провайдеры)
- [📁 Структура проекта](#-структура-проекта)
- [⚙️ Настройка окружения](#️-настройка-окружения)
- [🎨 Темы оформления](#-темы-оформления)
- [🐛 Решение проблем](#-решение-проблем)
- [📝 Лицензия](#-лицензия)

## О проекте

Flask LLM Platform — это образовательный веб-проект, предоставляющий доступ к различным AI-консультантам, специализирующимся на разных областях IT. Платформа поддерживает несколько AI-провайдеров и тем оформления.

**Цель проекта**: Демонстрация интеграции современных AI-технологий в веб-приложения для образовательных целей.

## 🛠 Технологии

- **Backend**: Flask, SQLAlchemy, OpenAI-совместимые API
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **База данных**: SQLite
- **AI Провайдеры**: Mistral AI, Yandex GPT, Ollama, LM Studio
- **Стилизация**: CSS Variables, Flexbox/Grid

## 🚀 Быстрый старт

### 1. Клонирование репозитория

```bash
git clone https://github.com/your-username/flask-llm-platform.git
cd flask-llm-platform
```

### 2. Создание виртуального окружения

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

> **Примечание для Windows**: Если возникает ошибка выполнения сценариев, выполните в PowerShell (Администратор):
> ```powershell
> Set-ExecutionPolicy RemoteSigned
> ```
> Ответьте `A` на запрос.

### 3. Установка зависимостей

```bash
pip install -r requirements.txt
```

### 4. Настройка переменных окружения

Создайте файл `.env` в корне проекта:

```env
# Обязательные настройки - выберите хотя бы одного провайдера

# Mistral AI (рекомендуется)
MISTRAL_API_KEY=your_mistral_api_key_here

# Yandex GPT
YA_API_KEY=your_yandex_api_key_here
YA_FOLDER_ID=your_folder_id_here

# Ollama (локальный)
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama3

# LM Studio (локальный)
LM_STUDIO_BASE_URL=http://localhost:1234
LM_STUDIO_MODEL=your/model-name

# Активный AI провайдер (MISTRAL, YANDEX, OLLAMA, LM_STUDIO)
AI_PROVIDER=MISTRAL
```

### 5. Запуск приложения

```bash
python app.py
```

### 6. Открытие в браузере

Перейдите по адресу: [http://127.0.0.1:5000](http://127.0.0.1:5000)

## 👥 AI Консультанты

Платформа предоставляет 7 специализированных AI-консультантов:

### 1. 👋 Демо-консультант
- **Файл промпта**: `prompts/prompt_0_Demo_Consultant_prodavec.txt`
- **Описание**: Пробная консультация по продажам и знакомство с платформой
- **Назначение**: Демонстрация возможностей платформы новым пользователям

### 2. 🤖 Разработчик ботов
- **Файл промпта**: `prompts/prompt_1_Dev_BotsAI.txt`
- **Описание**: Помощь в создании чат-ботов любой сложности
- **Компетенции**: Архитектура ботов, выбор технологий, реализация функций

### 3. ⚡ N8N Автоматизация
- **Файл промпта**: `prompts/prompt_2_creator_N8N.txt`
- **Описание**: Создание автоматизаций и виртуальных агентов
- **Компетенции**: Рабочие процессы, интеграции, оптимизация

### 4. 📱 Telegram боты
- **Файл промпта**: `prompts/prompt_3_Telegram.txt`
- **Описание**: Разработка ботов для Telegram на Python
- **Компетенции**: python-telegram-bot, aiogram, обработка сообщений

### 5. 🌐 Flask Веб-разработка
- **Файл промпта**: `prompts/prompt_4_HTMLapp.txt`
- **Описание**: Создание веб-приложений с интеграцией ИИ
- **Компетенции**: Flask, API, базы данных, безопасность

### 6. 💼 Консультант по внедрению
- **Файл промпта**: `prompts/prompt_5_Bot_choise_&_Role.txt`
- **Описание**: Подбор оптимальных решений для бизнеса
- **Компетенции**: Анализ требований, сравнение технологий, план внедрения

### 7. 🔧 VS Code Помощник
- **Файл промпта**: `prompts/prompt_6_settings_VScode_helper.txt`
- **Описание**: Настройка и решение проблем в VS Code
- **Компетенции**: Расширения, отладка, настройка окружения

## 🤖 AI Провайдеры

### Mistral AI (рекомендуется)
- **Тип**: Облачный API
- **Скорость**: Высокая
- **Качество**: Отличное
- **Настройка**: Требуется API ключ

**Получение ключа:**
1. Зарегистрируйтесь на [Mistral AI](https://console.mistral.ai/)
2. Получите API ключ в разделе API Keys
3. Добавьте в `.env`: `MISTRAL_API_KEY=your_key_here`

### Yandex GPT
- **Тип**: Облачный API
- **Скорость**: Высокая  
- **Качество**: Хорошее
- **Настройка**: Требуется аккаунт Yandex Cloud

**Получение ключа:**
1. Создайте аккаунт [Yandex Cloud](https://cloud.yandex.ru/)
2. Следуйте [инструкции](https://yandex.cloud/ru/docs/foundation-models/operations/get-api-key)
3. Добавьте в `.env`: `YA_API_KEY` и `YA_FOLDER_ID`

### Ollama (локальный)
- **Тип**: Локальный
- **Скорость**: Зависит от hardware
- **Качество**: Хорошее
- **Настройка**: Установите [Ollama](https://ollama.ai/)

**Установка:**
```bash
# Установка Ollama
curl -fsSL https://ollama.ai/install.sh | sh

# Загрузка модели
ollama pull llama3
```

### LM Studio (локальный)
- **Тип**: Локальный GUI
- **Скорость**: Зависит от hardware
- **Качество**: Хорошее
- **Настройка**: Скачайте [LM Studio](https://lmstudio.ai/)

**Настройка:**
1. Скачайте и установите LM Studio
2. Загрузите нужную модель через интерфейс
3. Запустите локальный сервер в LM Studio
4. Укажите URL и модель в `.env`

## 📁 Структура проекта

```
flask-llm-platform/
├── app.py                          # Основное Flask приложение
├── models.py                       # Модели БД и AI сервисы
├── migrate_db.py                   # Миграции базы данных
├── test_api.py                     # Тестирование API ключей
├── requirements.txt                # Зависимости Python
├── .env                           # Переменные окружения (не в git)
├── .gitignore                     # Игнорируемые файлы
├── README.md                      # Документация
├── prompts/                       # Промпты AI консультантов
│   ├── prompt_0_Demo_Consultant_prodavec.txt
│   ├── prompt_1_Dev_BotsAI.txt
│   ├── prompt_2_creator_N8N.txt
│   ├── prompt_3_Telegram.txt
│   ├── prompt_4_HTMLapp.txt
│   ├── prompt_5_Bot_choise_&_Role.txt
│   └── prompt_6_settings_VScode_helper.txt
├── static/
│   ├── style.css                  # Стили Ubuntu/Windows тем
│   └── script.js                  # Клиентский JavaScript
└── templates/
    └── index.html                 # Главный HTML шаблон
```

## ⚙️ Настройка окружения

### Полная конфигурация .env файла

```env
# =============================================
# MISTRAL AI CONFIGURATION
# =============================================
MISTRAL_API_KEY=your_mistral_api_key_here

# =============================================
# YANDEX GPT CONFIGURATION
# =============================================
YA_API_KEY=your_yandex_api_key_here
YA_FOLDER_ID=your_folder_id_here

# =============================================
# OLLAMA CONFIGURATION
# =============================================
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama3

# =============================================
# LM STUDIO CONFIGURATION
# =============================================
LM_STUDIO_BASE_URL=http://localhost:1234
LM_STUDIO_MODEL=qwen/qwen3-4b-thinking-2507

# =============================================
# APPLICATION SETTINGS
# =============================================
AI_PROVIDER=MISTRAL
SECRET_KEY=your-secret-key-change-in-production
```

### Приоритет провайдеров

Платформа автоматически выбирает доступного провайдера в порядке:
1. **MISTRAL** (если доступен API ключ)
2. **YANDEX** (если доступны ключи)
3. **LM_STUDIO** (если сервер доступен)
4. **OLLAMA** (резервный вариант)
5. **FALLBACK** (заглушка)

## 🎨 Темы оформления

Платформа поддерживает две визуальные темы:

### 🎨 Ubuntu Theme
- Стиль операционной системы Ubuntu
- Оранжево-фиолетовая цветовая схема
- Скругленные углы элементов

### 🪟 Windows Vista Theme
- Стиль Windows Vista/Aero
- Синяя цветовая схема
- Градиентные фоны и тени

**Переключение тем**: Используйте кнопки в панели управления внизу страницы

## 🐛 Решение проблем

### ❌ "API ключ не работает"
```bash
# Проверьте ключи
python test_api.py
```

### ❌ "База данных не обновляется"
```bash
# Выполните миграцию
python migrate_db.py
```

### ❌ "Ошибка импорта библиотек"
```bash
# Переустановите зависимости
pip install -r requirements.txt
```

### ❌ "Страница не открывается"
- Убедитесь, что порт 5000 свободен
- Проверьте firewall настройки
- Попробуйте: `python app.py --host=0.0.0.0 --port=5000`

### ❌ "AI не отвечает"
1. Проверьте подключение к интернету (для облачных провайдеров)
2. Убедитесь, что локальные серверы (Ollama/LM Studio) запущены
3. Проверьте правильность API ключей в `.env`

### ❌ "Ошибка виртуального окружения"
```bash
# Удалите и пересоздайте окружение
deactivate
rm -rf venv
python -m venv venv
# Активируйте и установите зависимости снова
```

## 📝 Лицензия

Этот проект создан для образовательных целей как альтернативная, усложненная, итоговая работа по личной инициативе. Распространяется под MIT лицензией.

---

## 🤝 Поддержка

Если у вас возникли проблемы:

1. Проверьте этот README
2. Убедитесь, что все шаги установки выполнены
3. Проверьте правильность файла `.env`
4. Запустите `python test_api.py` для диагностики

### 💡 Оптимальная последовательность:
bash
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # macOS/Linux

pip install --upgrade pip wheel setuptools
pip install openai mistralai requests flask flask-sqlalchemy python-dotenv
pip install -r requirements.txt
Причина: Некоторые пакеты (особенно mistralai) могут иметь проблемы с зависимостями при установке через requirements.txt

📦 Критические пакеты для установки вручную:
bash
# Обязательно установи эти пакеты ДО установки из requirements.txt:
pip install --upgrade pip
pip install wheel setuptools

# Основные зависимости для AI:
pip install openai mistralai requests

# Flask и база данных:
pip install flask flask-sqlalchemy python-dotenv

# Для работы с датами:
pip install python-dateutil

**Техническая поддержка**: ["@SlovLive"](https://t.me/SlovLive) //  UsdtFreelancer@gmail.com

**Примечание для учебного заведения**: Данный проект демонстрирует навыки веб-разработки, интеграции AI API, работы с базами данных и создания многофункциональных веб-приложений. Создан на основе написания сложных Многоступенчатых, Уточняющих, Вопросительных, Инструктивных, Prompts с примерами желаемых результатов -  при помощи консультантов DeepSeek, Yandex, OpenAi, Grok. Локальных моделей на базе LM Studio qwen/qwen3-4b-thinking-2507.

p.s. Тяга к экспериментам - это начало неожиданных проектов реализованных из фантазии. Для самореализации и Выделения из общей массы ;) Хочу работать!!!
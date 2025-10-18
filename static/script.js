// Инициализация при загрузке страницы
document.addEventListener('DOMContentLoaded', function() {
    initializeChat();
    initializeThemeSwitcher();
    initializeUtilityButtons();
    loadCurrentTheme();
});

function initializeChat() {
    const chatForm = document.getElementById('chat-form');
    const chatBox = document.getElementById('chat-box');
    const userInput = document.getElementById('user-input');
    const consultantType = document.getElementById('consultant-type').value;

    chatForm.addEventListener('submit', async function(e) {
        e.preventDefault();
        const userMessage = userInput.value.trim();
        if (!userMessage) return;

        // Добавляем сообщение пользователя в чат
        addMessage(userMessage, 'user');
        userInput.value = '';
        userInput.disabled = true;
        
        // Показываем индикатор загрузки
        const loadingId = showLoadingIndicator();

        try {
            // Отправляем запрос на сервер
            const response = await fetch('/chat', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    message: userMessage,
                    consultant_type: consultantType
                })
            });

            // Убираем индикатор загрузки
            removeLoadingIndicator(loadingId);

            const data = await response.json();
            
            if (response.ok) {
                addMessage(data.reply, 'llm');
            } else {
                addMessage('Ошибка при получении ответа: ' + (data.reply || 'Неизвестная ошибка'), 'error');
            }
        } catch (error) {
            removeLoadingIndicator(loadingId);
            console.error('Ошибка:', error);
            addMessage('Ошибка соединения с сервером', 'error');
        } finally {
            userInput.disabled = false;
            userInput.focus();
        }
    });

    // Автопрокрутка к новым сообщениям
    function scrollToBottom() {
        chatBox.scrollTop = chatBox.scrollHeight;
    }

   /// function addMessage(text, type) {
       /// const messageDiv = document.createElement('div');
      ///  messageDiv.className = `message ${type}`;
        
       /// const prefix = type === 'user' ? 'Вы:' : 
        ///              type === 'error' ? 'Ошибка:' : 
        ///              document.querySelector('.consultant-info h2').textContent + ':'; // преднастроенный строчный текст для работы закоментировать нижнюю функцию !!! 
                                                                                          // А эту раскоментировать!!!  
        // Экранирование HTML для безопасности
      ///  const escapedText = escapeHtml(text);
      ///  messageDiv.innerHTML = `<strong>${prefix}</strong> ${escapedText}`;
       /// chatBox.appendChild(messageDiv);
      ///  scrollToBottom();
      function addMessage(text, type) {                 //Начало функции
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${type}`;
    
    const prefix = type === 'user' ? 'Вы:' : 
                  type === 'error' ? 'Ошибка:' : 
                  document.querySelector('.consultant-info h2').textContent + ':';
    
    // Экранирование HTML для безопасности
    const escapedText = escapeHtml(text);
    
    // Форматирование текста от ассистента
    let formattedText = escapedText;
    if (type === 'llm') {
        formattedText = formatAssistantText(escapedText);
    }
    
    messageDiv.innerHTML = `<strong>${prefix}</strong> ${formattedText}`;
    chatBox.appendChild(messageDiv);
    scrollToBottom();
}

// Новая функция для форматирования текста ассистента
function formatAssistantText(text) {
    return text
        // Заменяем **текст** на жирный
        .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
        // Заменяем двойные переносы строк на разделение абзацев
        .replace(/\n\n/g, '</p><p>')
        // Заменяем одиночные переносы на пробелы (убираем лишние разрывы)
        .replace(/\n/g, ' ')
        // Обрабатываем нумерованные списки
        .replace(/(\d+\.)\s/g, '<br>$1 ')
        // Обрабатываем маркированные списки
        .replace(/(-)\s/g, '<br>• ')
        // Оборачиваем в параграф для лучшего контроля отступов
        .replace(/^(.*)$/, '<p>$1</p>')
        // Убираем лишние <br> в начале
        .replace(/^<br>/, ''); // Убираем все <br> в начале !!! конец функции !!!
    }

    function showLoadingIndicator() {
        const loadingDiv = document.createElement('div');
        loadingDiv.className = 'message llm';
        loadingDiv.id = 'loading-' + Date.now();
        loadingDiv.innerHTML = '<strong>Система:</strong> <em>Печатает...</em>';
        chatBox.appendChild(loadingDiv);
        scrollToBottom();
        return loadingDiv.id;
    }

    function removeLoadingIndicator(id) {
        const loadingElement = document.getElementById(id);
        if (loadingElement) {
            loadingElement.remove();
        }
    }

    // Функция для экранирования HTML
    function escapeHtml(unsafe) {
        return unsafe
            .replace(/&/g, "&amp;")
            .replace(/</g, "&lt;")
            .replace(/>/g, "&gt;")
            .replace(/"/g, "&quot;")
            .replace(/'/g, "&#039;");
    }
}

function initializeThemeSwitcher() {
    const themeButtons = document.querySelectorAll('.theme-btn');
    
    themeButtons.forEach(button => {
        button.addEventListener('click', function() {
            const theme = this.getAttribute('data-theme');
            switchTheme(theme);
        });
    });
}

function initializeUtilityButtons() {
    // Кнопка очистки истории
    const clearBtn = document.querySelector('.clear-history');
    if (clearBtn) {
        clearBtn.addEventListener('click', clearHistory);
    }
}

async function switchTheme(themeName) {
    try {
        const response = await fetch('/change_theme/' + themeName, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            }
        });

        const data = await response.json();
        
        if (data.success) {
            // Обновляем активную кнопку темы
            document.querySelectorAll('.theme-btn').forEach(btn => {
                btn.classList.remove('active');
            });
            document.querySelector(`[data-theme="${themeName}"]`).classList.add('active');
            
            // Применяем тему
            document.body.className = 'theme-' + themeName;
        } else {
            console.error('Ошибка смены темы:', data.message);
        }
    } catch (error) {
        console.error('Ошибка:', error);
    }
}

async function loadCurrentTheme() {
    try {
        const response = await fetch('/get_theme');
        const data = await response.json();
        
        if (data.theme) {
            // Устанавливаем активную кнопку темы
            document.querySelectorAll('.theme-btn').forEach(btn => {
                btn.classList.remove('active');
            });
            document.querySelector(`[data-theme="${data.theme}"]`).classList.add('active');
            
            // Применяем тему
            document.body.className = 'theme-' + data.theme;
        }
    } catch (error) {
        console.error('Ошибка загрузки темы:', error);
    }
}

// Функция для очистки истории
async function clearHistory() {
    const consultantType = document.getElementById('consultant-type').value;
    
    if (confirm('Вы уверены, что хотите очистить историю чата?')) {
        try {
            const response = await fetch('/clear_history', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    consultant_type: consultantType
                })
            });

            const data = await response.json();
            
            if (data.success) {
                alert(data.message);
                // Очищаем видимую историю
                document.getElementById('chat-box').innerHTML = '';
            } else {
                alert('Ошибка при очистке истории: ' + data.message);
            }
        } catch (error) {
            console.error('Ошибка:', error);
            alert('Ошибка соединения с сервером');
        }
    }
}

// Глобальные функции для использования в HTML
window.switchTheme = switchTheme;
window.clearHistory = clearHistory;
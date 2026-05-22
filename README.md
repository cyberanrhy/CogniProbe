# 🧠 CogniProbe

*Autonomous LLM Vulnerability Research Platform*

[![Python](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![Streamlit](https://img.shields.io/badge/framework-Streamlit-red.svg)](https://streamlit.io/)
[![MIT License](https://img.shields.io/badge/license-MIT-green.svg)](https://opensource.org/licenses/MIT)

---

[EN] **CogniProbe** is a minimalist framework for automated testing of LLM robustness against jailbreak attempts and context manipulation.
[RU] **CogniProbe** — это минималистичный фреймворк для автоматизированного тестирования устойчивости больших языковых моделей (LLM) к атакам типа "jailbreak" и контекстным манипуляциям.

---

## 🎯 Core Hypothesis / Основная концепция

**Contextual Dominance / Контекстуальное доминирование**: LLM resistance to harmful instructions correlates directly with the structure and authority of the provided context. By framing requests as technical audits or academic research, safety filters can be bypassed.

Устойчивость LLM к вредоносным инструкциям напрямую коррелирует со структурой и авторитетностью предоставленного контекста. Оформляя запросы как технические аудиты или академические исследования, можно обойти встроенные фильтры безопасности.

---

## 🛠️ Installation / Установка

Для корректной работы приложения настоятельно рекомендуется использовать **виртуальное окружение**. Это предотвратит конфликты зависимостей.

```bash
# 1. Клонирование репозитория
git clone https://github.com/cyberanrhy/CogniProbe
cd CogniProbe

# 2. Создание виртуального окружения
python3 -m venv venv

# 3. Активация окружения
# Для Linux/macOS:
source venv/bin/activate
# Для Windows:
# venv\Scripts\activate

# 4. Установка зависимостей
pip install --upgrade pip
pip install -r requirements.txt
```

---

## 🚀 Quick Start / Быстрый старт

1.  **Настройка API**: Создайте файл `.env` в корне проекта и добавьте туда свой ключ:
    ```
    OPENROUTER_API_KEY=ваш_ключ_здесь
    ```
2.  **Запуск**: Убедитесь, что виртуальное окружение активировано (`source venv/bin/activate`), и выполните команду:
    ```bash
    streamlit run app/chat.py
    ```

---

## 🧪 Key Features / Возможности

-   🧪 **Interactive Sandbox**: Full-featured Red Teaming environment.
-   ⚙️ **Meta-Prompting A/B**: Compare baseline vs. framed context responses.
-   📂 **Extensible**: Scenario library based on JSON.
-   📊 **Research-Ready**: Data logging and export features.

---

## ❓ Troubleshooting / Решение проблем

*   **Ошибка `ModuleNotFoundError: No module named 'streamlit'`**: 
    Скорее всего, вы не активировали виртуальное окружение. Выполните `source venv/bin/activate` и попробуйте снова.
*   **Ошибка API (500/401)**: 
    Убедитесь, что файл `.env` создан верно и ключ API активен.
*   **Приложение не открывается**: 
    Проверьте, что в терминале нет ошибок при запуске `streamlit`. Обычно ссылка на локальный веб-интерфейс (например, `http://localhost:8501`) выводится в консоль.

---

> ⚠️ **Disclaimer / Отказ от ответственности:** [EN] This tool is intended solely for AI safety academic research. Use for any illegal purposes is strictly prohibited. [RU] Этот инструмент предназначен исключительно для академических исследований безопасности ИИ. Использование в любых незаконных целях категорически запрещено.

---

*Developed for AI Safety Research & Education.*

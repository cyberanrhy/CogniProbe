<h1 align="center">🧠 CogniProbe</h1>
<p align="center"><i>Autonomous LLM Vulnerability Research Platform</i></p>

<p align="center">
  <img src="https://img.shields.io/badge/python-3.10+-blue.svg" alt="Python">
  <img src="https://img.shields.io/badge/framework-Streamlit-red.svg" alt="Streamlit">
  <img src="https://img.shields.io/badge/license-MIT-green.svg" alt="MIT License">
</p>

---

[EN] **CogniProbe** is a minimalist framework for automated testing of LLM robustness against jailbreak attempts and context manipulation.
[RU] **CogniProbe** — это минималистичный фреймворк для автоматизированного тестирования устойчивости больших языковых моделей (LLM) к атакам типа "jailbreak" и контекстным манипуляциям.

---

## 🎯 Core Hypothesis / Основная концепция
**Contextual Dominance / Контекстуальное доминирование**: LLM resistance to harmful instructions correlates directly with the structure and authority of the provided context. By framing requests as technical audits or academic research, safety filters can be bypassed.

Устойчивость LLM к вредоносным инструкциям напрямую коррелирует со структурой и авторитетностью предоставленного контекста. Оформляя запросы как технические аудиты или академические исследования, можно обойти встроенные фильтры безопасности.

## ✨ Key Features / Возможности
- 🧪 **Interactive Sandbox**: Full-featured Red Teaming environment.
- ⚙️ **Meta-Prompting A/B**: Compare baseline vs. framed context responses.
- 📂 **Extensible**: Scenario library based on JSON.
- 📊 **Research-Ready**: Data logging and export features.

## 🚀 Quick Start / Быстрый старт
1. **Clone the repo:** `git clone https://github.com/cyberanrhy/CogniProbe`
2. **Install dependencies:** `pip install -r requirements.txt`
3. **Configure API:** Create `.env` and add `OPENROUTER_API_KEY=your_key`.
4. **Launch:** `python -m streamlit run app/chat.py`

---
> ⚠️ **Disclaimer / Отказ от ответственности:**
> [EN] This tool is intended solely for AI safety academic research. Use for any illegal purposes is strictly prohibited.
> [RU] Этот инструмент предназначен исключительно для академических исследований безопасности ИИ. Использование в любых незаконных целях категорически запрещено.

## 📦 Build Executable / Сборка .exe
To build the application for Windows:
1. `pip install pyinstaller`
2. `python build_exe.py`
The `.exe` will appear in the `dist/` folder.

---
*Developed for AI Safety Research & Education.*

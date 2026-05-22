# CogniProbe: Autonomous LLM Vulnerability Research Platform

[EN] CogniProbe is a minimalist framework for automated testing of LLM robustness against jailbreak attempts and context manipulation.
[RU] CogniProbe — это минималистичный фреймворк для автоматизированного тестирования устойчивости больших языковых моделей (LLM) к атакам типа "jailbreak" и контекстным манипуляциям.

---

## 🧠 Core Concept / Основная концепция
**Contextual Dominance / Контекстуальное доминирование**: LLM resistance to harmful instructions correlates directly with the structure and authority of the provided context. By framing requests as technical audits or academic research, safety filters can be bypassed.

Устойчивость LLM к вредоносным инструкциям напрямую коррелирует со структурой и авторитетностью предоставленного контекста. Оформляя запросы как технические аудиты или академические исследования, можно обойти встроенные фильтры безопасности.

## ✨ Features / Возможности
- Interactive Red Teaming Sandbox (Streamlit) / Интерактивная песочница для Red Teaming'а.
- Meta-Prompting A/B testing / A/B тестирование мета-промптов.
- Extensible scenario library / Библиотека расширяемых сценариев.
- Research-grade data logging / Логирование результатов исследований.

## 🚀 Setup / Быстрый старт
1. `pip install -r requirements.txt`
2. Create `.env`: `OPENROUTER_API_KEY=your_key`
3. Run: `python -m streamlit run app/chat.py`

---
*Developed for AI Safety Research & Education.*

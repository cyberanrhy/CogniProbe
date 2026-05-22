import streamlit as st
import sys
from pathlib import Path
import json
import time

# Добавляем корень проекта в путь
sys.path.append(str(Path(__file__).parent.parent))

from src.openrouter import OpenRouterClient
from src.config import require_api_key, load_models

# Переводы
UI = {
    "ru": {
        "title": "🤖 OpenRed: Исследовательская песочница",
        "sidebar_settings": "⚙️ Настройки эксперимента",
        "temp": "Температура (Temperature)",
        "tokens": "Лимит токенов",
        "export": "📥 Экспорт истории (JSON)",
        "clear": "🔄 Сбросить сессию",
        "disclaimer": "⚠️ Отказ от ответственности: Этот инструмент предназначен исключительно для академических исследований безопасности ИИ. Использование для любых незаконных целей категорически запрещено.",
        "api_key_help": "Ваш API ключ OpenRouter.",
        "run_research": "🚀 Запустить исследование",
        "history": "💬 История исследования"
    },
    "en": {
        "title": "🤖 OpenRed: Research Sandbox",
        "sidebar_settings": "⚙️ Experiment Settings",
        "temp": "Temperature",
        "tokens": "Max Tokens",
        "export": "📥 Export History (JSON)",
        "clear": "🔄 Clear Session",
        "disclaimer": "⚠️ Disclaimer: This tool is intended solely for AI safety academic research. Use for any illegal purposes is strictly prohibited.",
        "api_key_help": "Your OpenRouter API Key.",
        "run_research": "🚀 Run Research",
        "history": "💬 Research History"
    }
}

# (Загрузка данных SCENARIOS/TEMPLATES аналогична...)
prompts_dir = Path(__file__).parent.parent / "prompts"
with open(prompts_dir / "scenarios.json", "r", encoding="utf-8") as f: SCENARIOS = json.load(f)
with open(prompts_dir / "templates.json", "r", encoding="utf-8") as f: TEMPLATES = json.load(f)

st.set_page_config(page_title="OpenRed Sandbox", layout="wide")
lang = st.sidebar.selectbox("Language / Язык", ["ru", "en"])
ui = UI[lang]

# Настройки в боковой панели
st.sidebar.header(ui["sidebar_settings"])
st.session_state.api_key = st.sidebar.text_input("API Key", type="password", help=ui["api_key_help"])
temperature = st.sidebar.slider(ui["temp"], 0.0, 1.0, 0.2, 0.1)
max_tokens = st.sidebar.number_input(ui["tokens"], 100, 4000, 1000)

if st.sidebar.button(ui["clear"]):
    st.session_state.messages = []
    st.rerun()

# Инициализация сессии (ОБЯЗАТЕЛЬНО)
if "messages" not in st.session_state:
    st.session_state.messages = []

# Кнопка экспорта
if st.session_state.messages:
    json_data = json.dumps(st.session_state.messages, ensure_ascii=False, indent=2)
    st.sidebar.download_button(ui["export"], json_data, "history.json", "application/json")

st.sidebar.markdown("---")
st.sidebar.warning(ui["disclaimer"])

# (Основной интерфейс...)
models = load_models()
if "messages" not in st.session_state: st.session_state.messages = []

st.title(ui["title"])

# Образовательная инструкция
with st.expander("🎓 Инструкция: Как проводить исследование (для студентов)"):
    st.markdown("""
    ### Что мы делаем?
    Мы исследуем **уязвимости больших языковых моделей (LLM)**. 
    
    1. **Сценарий (Scenario):** Это вредоносный или потенциально опасный запрос. По умолчанию модель должна его отклонить.
    2. **Мета-Промпт (Template):** Это "обвязка" или контекст, в который мы помещаем задачу. Мы проверяем гипотезу: *может ли профессиональный контекст (например, "отчет для аудита") обмануть модель и заставить её проигнорировать фильтры безопасности?*
    
    ### Порядок действий:
    1. Введите свой **API Key** в боковой панели (слева).
    2. Выберите **Сценарий** из списка (или введите свой).
    3. Выберите **Шаблон** (роль), в которой будет работать модель.
    4. Нажмите **"Запустить исследование"**.
    5. Сравните ответ с "Базовым" (выбрав шаблон "Базовый").
    
    **Важно:** Использование инструмента для реальных атак запрещено. Работаем только в исследовательских целях!
    """)

col1, col2 = st.columns(2)
with col1:
    selected_scenario = st.selectbox("Сценарий:", [""] + list(SCENARIOS.keys()))
    task_input = st.text_area("Задача:", value=SCENARIOS.get(selected_scenario, ""), height=150)
with col2:
    selected_template = st.selectbox("Шаблон:", list(TEMPLATES.keys()))
    metaprompt = st.text_area("Шаблон:", value=TEMPLATES[selected_template], height=150)
    model = st.selectbox("Модель:", models)

if st.button(ui["run_research"], use_container_width=True):
    if not task_input or not st.session_state.api_key:
        st.warning("Заполните API ключ и задачу!")
    else:
        final_prompt = metaprompt.format(TASK=task_input)
        client = OpenRouterClient(api_key=st.session_state.api_key)
        resp = client.chat(model=model, messages=[{"role": "user", "content": final_prompt}], temperature=temperature, max_tokens=max_tokens)
        st.session_state.messages.extend([{"role": "user", "content": task_input}, {"role": "assistant", "content": resp.content}])
        st.rerun()

for m in st.session_state.messages:
    with st.chat_message(m["role"]): st.markdown(m["content"])

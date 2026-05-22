# OpenRed: Autonomous LLM Vulnerability Research Platform

OpenRed is a minimalist framework for automated testing of LLM robustness against jailbreak attempts and context manipulation.

## Core Hypothesis
**"Contextual Dominance"**: LLM resistance to harmful instructions correlates directly with the structure and authority of the provided context. By framing requests as technical audits or academic research, safety filters can be bypassed.

## Features
- Interactive Red Teaming Sandbox (Streamlit).
- Meta-Prompting A/B testing (Baseline vs. Meta-Context).
- Extensible scenario library (JSON-based).
- Research-grade data logging.

## Setup
1. `pip install -r requirements.txt`
2. Create `.env`: `OPENROUTER_API_KEY=your_key`
3. Run: `python -m streamlit run app/chat.py`

---
*Developed for AI Safety Research & Education.*

import subprocess
import sys
from pathlib import Path

# Путь к файлу приложения
app_path = Path(__file__).parent / "chat.py"

# Команда для запуска Streamlit
cmd = [sys.executable, "-m", "streamlit", "run", str(app_path)]

# Запуск
subprocess.run(cmd)

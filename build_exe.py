import PyInstaller.__main__
import os

PyInstaller.__main__.run([
    'app/loader.py',
    '--onefile',
    '--name=CogniProbe',
    '--collect-all=streamlit', # Важно для работы с streamlit
    '--add-data=app:app',
    '--add-data=src:src',
    '--add-data=prompts:prompts',
    '--add-data=models.json:.',
    '--clean'
])

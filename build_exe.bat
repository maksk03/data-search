@echo off
cd /d "%~dp0"
python -m pip install -r requirements-build.txt
python -m PyInstaller --noconfirm --clean --onefile --windowed --name DataSearchApp --icon assets\app_icon.ico --distpath . --workpath build --specpath build app.py
pause

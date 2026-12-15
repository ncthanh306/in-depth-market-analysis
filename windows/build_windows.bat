@echo off
setlocal
cd /d %~dp0\..
py -3 -m venv .venv
call .venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r windows\requirements.txt
pyinstaller --noconfirm --clean --windowed --onefile --name PHAN_TICH_THI_TRUONG --add-data "index.html;." windows\main.py
if errorlevel 1 exit /b 1
echo Build complete: dist\PHAN_TICH_THI_TRUONG.exe
pause

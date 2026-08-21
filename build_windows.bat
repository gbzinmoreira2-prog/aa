@echo off
setlocal
python -m pip install -r requirements.txt pyinstaller
python -m PyInstaller --noconfirm --clean --windowed --name AA-Color-Match app.py
if errorlevel 1 (
  echo Build failed.
  exit /b 1
)
echo.
echo Build concluido: dist\AA-Color-Match\AA-Color-Match.exe
endlocal

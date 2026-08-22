@echo off
setlocal
set "SRC=%~dp0Scripts\Utility"
set "DST=%APPDATA%\Blackmagic Design\DaVinci Resolve\Support\Fusion\Scripts\Utility"
if not exist "%DST%" mkdir "%DST%"
copy /Y "%SRC%\AA Reference Color.py" "%DST%\AA Reference Color.py" >nul
if errorlevel 1 (
  echo ERRO: nao foi possivel copiar o script.
  pause
  exit /b 1
)
echo.
echo AA Reference Color instalado em:
echo %DST%
echo.
echo Feche e abra o DaVinci Resolve novamente.
echo Depois use Workspace ^> Scripts ^> Utility ^> AA Reference Color.
pause

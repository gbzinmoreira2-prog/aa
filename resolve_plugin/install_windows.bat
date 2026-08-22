@echo off
setlocal
set "SRC=%~dp0Scripts\Utility"
set "DST=%APPDATA%\Blackmagic Design\DaVinci Resolve\Fusion\Scripts\Utility"
if not exist "%DST%" mkdir "%DST%"
copy /Y "%SRC%\AA Reference Color.py" "%DST%\AA Reference Color.py" >nul
if not exist "%DST%\AA Reference Color" mkdir "%DST%\AA Reference Color"
echo.
echo AA Reference Color instalado como script do DaVinci Resolve.
echo Abra o Resolve e use Workspace ^> Scripts ^> Utility ^> AA Reference Color.
pause

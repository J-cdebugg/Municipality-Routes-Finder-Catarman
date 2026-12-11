@echo off
setlocal
cd /d "%~dp0"
echo ================================================
echo CATARMAN MUNICIPALITY ROUTE FINDER
echo ================================================
where py >nul 2>nul
if %errorlevel%==0 (
    py -3 main.py
) else (
    where python >nul 2>nul
    if %errorlevel%==0 (
        python main.py
    ) else (
        echo Python 3 was not found.
        echo Install Python 3.9 or newer from https://www.python.org/downloads/
    )
)
echo.
echo The program has closed. You may now close this window.
pause
endlocal

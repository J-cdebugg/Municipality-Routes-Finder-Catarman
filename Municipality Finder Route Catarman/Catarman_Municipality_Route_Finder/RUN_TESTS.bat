@echo off
setlocal
cd /d "%~dp0"
echo ================================================
echo RUNNING PROJECT TESTS
echo ================================================
where py >nul 2>nul
if %errorlevel%==0 (
    py -3 -m unittest discover -s tests -v
) else (
    where python >nul 2>nul
    if %errorlevel%==0 (
        python -m unittest discover -s tests -v
    ) else (
        echo Python 3 was not found. Install Python 3.9 or newer.
    )
)
echo.
pause
endlocal

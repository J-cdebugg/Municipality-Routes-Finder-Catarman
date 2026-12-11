@echo off
setlocal
cd /d "%~dp0"
echo ================================================
echo PROJECT DEMONSTRATION: BFS, DFS, AND NO ROUTE
echo ================================================
where py >nul 2>nul
if %errorlevel%==0 (
    py -3 demo.py
) else (
    where python >nul 2>nul
    if %errorlevel%==0 (
        python demo.py
    ) else (
        echo Python 3 was not found. Install Python 3.9 or newer.
    )
)
echo.
pause
endlocal

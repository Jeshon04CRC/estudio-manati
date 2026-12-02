@echo off
cd /d "%~dp0"
title Manatee Filter

echo ============================================
echo            MANATEE FILTER
echo ============================================
echo.

set "VENV_PY=.venv\Scripts\python.exe"

REM --- first run: create the environment and install the dependencies ---
if not exist "%VENV_PY%" (
  where python >nul 2>nul
  if errorlevel 1 (
    echo [ERROR] Python was not found.
    echo Install Python 3.11 from https://www.python.org/downloads/
    echo and in the installer TICK the box "Add python.exe to PATH".
    echo.
    pause
    exit /b 1
  )
  echo [1/2] First run: creating the environment and installing dependencies.
  echo       This can take several minutes and needs internet...
  echo.
  python -m venv .venv
  "%VENV_PY%" -m pip install --upgrade pip
  "%VENV_PY%" -m pip install -r requirements.txt
  if errorlevel 1 (
    echo.
    echo [ERROR] Installing the dependencies failed. Check your connection.
    echo The incomplete environment was removed; run this file again to retry.
    rmdir /s /q ".venv"
    pause
    exit /b 1
  )
)

echo.
echo [2/2] Processing...
echo.

REM %* = videos dragged onto this .bat. If there are none, process the input\ folder.
REM The environment's python is called directly (no "activate"), so the folder
REM can be renamed or moved without breaking anything.
"%VENV_PY%" manatee_filter.py %*

echo.
echo ============================================
echo   Finished. Look in the "output" folder.
echo ============================================
pause

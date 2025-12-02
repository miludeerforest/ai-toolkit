@echo off
setlocal enabledelayedexpansion

echo ======================================================================
echo AI Toolkit Environment Setup Script
echo ======================================================================

REM 1. Virtual Environment
echo [1/4] Checking Virtual Environment...
if exist "venv" (
    echo Virtual environment 'venv' already exists.
) else (
    echo Creating virtual environment 'venv'...
    python -m venv venv
    if errorlevel 1 (
        echo Failed to create virtual environment. Please ensure Python is installed and in your PATH.
        pause
        exit /b 1
    )
)

REM 2. Activate Venv
echo [2/4] Activating Virtual Environment...
call venv\Scripts\activate.bat
if errorlevel 1 (
    echo Failed to activate virtual environment.
    pause
    exit /b 1
)

REM 3. Install Dependencies
echo [3/4] Installing Dependencies...

echo Installing torch...
pip install torch
if errorlevel 1 echo Warning: Failed to install torch.

echo Installing requirements from requirements.txt...
pip install -r requirements.txt
if errorlevel 1 echo Warning: Failed to install requirements.

echo Upgrading core libraries (accelerate, transformers, diffusers, huggingface_hub)...
pip install --upgrade accelerate transformers diffusers huggingface_hub

echo Installing Modal...
pip install modal

echo.
echo ======================================================================
echo Setup Complete!
echo ======================================================================
echo.

set /p start_gui="Do you want to start the GUI now? (Y/N) [Y]: "
if /i "%start_gui%" neq "n" (
    echo Starting Gradio UI...
    python gradio_app.py
) else (
    echo.
    echo To start the GUI later, run:
    echo venv\Scripts\activate
    echo python gradio_app.py
    pause
)


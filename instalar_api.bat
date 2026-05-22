@echo off
chcp 65001 >nul
cd /d "%~dp0"

echo ============================================
echo   Fundamentos de API - Instalacao
echo ============================================
echo.

python --version >nul 2>&1
if errorlevel 1 (
    echo [ERRO] Python nao encontrado.
    echo Instale o Python 3.12 ou superior e marque a opcao "Add python.exe to PATH".
    echo Baixe em: https://www.python.org/downloads/
    echo.
    pause
    exit /b 1
)

echo [1/2] Instalando o gerenciador de pacotes uv...
python -m pip install uv
if errorlevel 1 (
    echo.
    echo [ERRO] Nao foi possivel instalar o uv.
    echo.
    pause
    exit /b 1
)

echo.
echo [2/2] Instalando dependencias do projeto...
uv sync
if errorlevel 1 (
    echo.
    echo [ERRO] Nao foi possivel instalar as dependencias.
    echo.
    pause
    exit /b 1
)

echo.
echo ============================================
echo   Instalacao concluida com sucesso!
echo ============================================
echo.
echo Agora execute o arquivo "iniciar_api.bat" para iniciar a API.
echo.
pause

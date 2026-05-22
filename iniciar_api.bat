@echo off
chcp 65001 >nul
cd /d "%~dp0"

echo ============================================
echo   Fundamentos de API - Iniciando servidor
echo ============================================
echo.

python --version >nul 2>&1
if errorlevel 1 (
    echo [ERRO] Python nao encontrado.
    echo Instale o Python antes de continuar.
    echo.
    pause
    exit /b 1
)

if not exist ".venv\" (
    echo [ERRO] Dependencias nao instaladas.
    echo Execute primeiro o arquivo "instalar_api.bat".
    echo.
    pause
    exit /b 1
)

echo A API estara disponivel em:
echo   http://127.0.0.1:8000
echo.
echo Documentacao para os alunos:
echo   http://127.0.0.1:8000/
echo.
echo Para encerrar o servidor, feche esta janela ou pressione Ctrl+C.
echo.

uv run uvicorn main:app --reload

echo.
pause

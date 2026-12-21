@echo off
rem Abre o site do Cadastro de Alunos com dois cliques.
rem Para desligar o site, feche esta janela.

rem Faz os acentos aparecerem corretamente
chcp 65001 >nul
title Cadastro de Alunos

rem Entra na pasta onde este arquivo está (%~dp0), seja ela qual for
cd /d "%~dp0"

rem Se o site já estiver rodando, só abre o navegador e termina
curl --silent --fail --output nul --max-time 2 http://127.0.0.1:8501/_stcore/health && (
    start "" http://localhost:8501
    exit /b 0
)

echo Iniciando o site... o navegador vai abrir sozinho.
echo Deixe esta janela aberta enquanto estiver usando. Para desligar o site, feche-a.
echo.
python -m streamlit run app.py

rem Só chega aqui se o Streamlit parar. Se foi por erro, mantém a janela aberta para você ler.
if errorlevel 1 (
    echo.
    echo O site não abriu. Se o erro acima for "No module named streamlit", rode nesta pasta:
    echo     python -m pip install -r requirements.txt
    echo.
    pause
)

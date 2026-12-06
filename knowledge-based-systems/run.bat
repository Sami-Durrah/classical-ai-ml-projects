@echo off
cd /d "%~dp0"
set PY=%~dp0..\.venv\Scripts\python.exe
if not exist "%PY%" set PY=python
echo Starting Streamlit on http://localhost:8504 (first start can take ~30s)
start "" cmd /c "timeout /t 12 >nul & start http://localhost:8504"
"%PY%" -m streamlit run app.py --server.port 8504 --server.headless true --browser.gatherUsageStats false

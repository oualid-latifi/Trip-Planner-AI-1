@echo off
rem Installe (la premiere fois) puis lance l'assistant sur http://localhost:8000
cd /d "%~dp0"
rem Certificats : ignore les variables qui pointent vers un fichier absent (sinon pip echoue)
if defined SSL_CERT_FILE if not exist "%SSL_CERT_FILE%" set "SSL_CERT_FILE="
if defined REQUESTS_CA_BUNDLE if not exist "%REQUESTS_CA_BUNDLE%" set "REQUESTS_CA_BUNDLE="
if defined CURL_CA_BUNDLE if not exist "%CURL_CA_BUNDLE%" set "CURL_CA_BUNDLE="
if not exist ".venv\Scripts\python.exe" python -m venv .venv
if not exist ".venv\Scripts\python.exe" py -3 -m venv .venv
if not exist ".venv\Scripts\python.exe" (echo ERREUR : installez Python 3.12 ou plus depuis python.org & pause & exit /b 1)
".venv\Scripts\python.exe" -c "import fastapi, uvicorn, sklearn, sqlalchemy, rapidfuzz" 2>nul || ".venv\Scripts\python.exe" -m pip install -r requirements.txt || (echo ERREUR pendant l'installation : verifiez Internet & pause & exit /b 1)
echo.
echo Assistant : laissez cette fenetre OUVERTE. Test : http://localhost:8000/health
echo.
".venv\Scripts\python.exe" -m uvicorn app.main:app --port 8000
pause

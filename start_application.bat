@echo off
echo Starting SmartEdu AI Chatbot Application...
echo.

echo Starting Backend Server...
start "Backend Server" cmd /k "cd backend && python start_app.py"

echo Waiting for backend to start...
timeout /t 3 /nobreak > nul

echo Starting Frontend Server...
start "Frontend Server" cmd /k "cd frontend && npm start"

echo.
echo Both services are starting...
echo.
echo Backend will be available at: http://localhost:5000
echo Frontend will be available at: http://localhost:3000
echo.
echo Press any key to close this window...
pause > nul 
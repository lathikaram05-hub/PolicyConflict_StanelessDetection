Write-Host "Starting AI Policy Guardian..." -ForegroundColor Green

# Start Backend
Write-Host "Starting FastAPI Backend on port 8000..." -ForegroundColor Cyan
Start-Process -FilePath "python" -ArgumentList "-m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000" -WorkingDirectory ".\backend" -NoNewWindow

# Start Frontend
Write-Host "Starting Vite Frontend on port 5173..." -ForegroundColor Cyan
Start-Process -FilePath "npm" -ArgumentList "run dev" -WorkingDirectory ".\frontend" -NoNewWindow

Write-Host "Application is running! Access the frontend at http://localhost:5173" -ForegroundColor Green

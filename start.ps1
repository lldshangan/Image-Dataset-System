# Image Dataset Management System - Start Script
# Run this script to start the project

Write-Host "=====================================" -ForegroundColor Cyan
Write-Host "  图片数据集管理系统 - 启动脚本" -ForegroundColor Cyan
Write-Host "=====================================" -ForegroundColor Cyan
Write-Host ""

# Check if uv is installed
if (-not (Get-Command uv -ErrorAction SilentlyContinue)) {
    Write-Host "[ERROR] uv 未安装. 请先安装 uv:" -ForegroundColor Red
    Write-Host "  powershell -ExecutionPolicy ByPass -c ""irm https://astral.sh/uv/install.ps1 | iex""" -ForegroundColor Yellow
    exit 1
}

# Install dependencies if needed
Write-Host "[1/3] 检查依赖..." -ForegroundColor Green
uv sync

# Run ruff format
Write-Host "[2/3] 代码格式化 (ruff)..." -ForegroundColor Green
uv run ruff format . --quiet

# Run mypy type check
Write-Host "[3/3] 类型检查 (mypy)..." -ForegroundColor Green
uv run mypy app --no-error-summary 2>$null

Write-Host ""
Write-Host "=====================================" -ForegroundColor Cyan
Write-Host "  启动服务器..." -ForegroundColor Cyan
Write-Host "=====================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "API 文档: http://localhost:8000/docs" -ForegroundColor Yellow
Write-Host "ReDoc:    http://localhost:8000/redoc" -ForegroundColor Yellow
Write-Host ""

# Start the server
uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

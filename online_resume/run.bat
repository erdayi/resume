@echo off
echo ========================================
echo    在线简历系统启动器 (Windows)
echo ========================================
echo.

REM 检查Python是否安装
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python未安装或不在PATH中
    echo 请安装Python 3.7+并添加到PATH
    pause
    exit /b 1
)

REM 检查依赖
echo 📦 检查依赖...
pip list | findstr "Flask" >nul 2>&1
if errorlevel 1 (
    echo ❌ Flask未安装，正在安装...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo ❌ 依赖安装失败
        pause
        exit /b 1
    )
) else (
    echo ✅ 依赖已安装
)

REM 初始化Git仓库
if not exist ".git" (
    echo 📁 初始化Git仓库...
    git init
    git add .
    git commit -m "Initial resume setup"
    echo ✅ Git仓库初始化完成
) else (
    echo ✅ Git仓库已存在
)

echo.
echo 🚀 启动在线简历系统...
echo 📱 简历展示: http://localhost:5000
echo ✏️ 简历编辑: http://localhost:5000/edit
echo 按 Ctrl+C 停止服务器
echo.

python app.py

pause

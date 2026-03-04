@echo off
chcp 65001 >nul
echo ========================================
echo    TodoList 安装程序
echo ========================================
echo.

:: 检查是否以管理员身份运行
net session >nul 2>&1
if %errorLevel% == 0 (
    echo [管理员模式]
) else (
    echo [普通用户模式]
)
echo.

:: 设置安装目录
set "INSTALL_DIR=%LOCALAPPDATA%\TodoList"
if not exist "%INSTALL_DIR%" mkdir "%INSTALL_DIR%"

echo 正在安装到: %INSTALL_DIR%
echo.

:: 复制文件
echo [1/3] 复制程序文件...
copy /Y "TodoList.exe" "%INSTALL_DIR%\" >nul
echo     ✓ 完成

:: 创建桌面快捷方式
echo [2/3] 创建快捷方式...
powershell -Command "$WshShell = New-Object -comObject WScript.Shell; $Shortcut = $WshShell.CreateShortcut('%USERPROFILE%\Desktop\TodoList.lnk'); $Shortcut.TargetPath = '%INSTALL_DIR%\TodoList.exe'; $Shortcut.WorkingDirectory = '%INSTALL_DIR%'; $Shortcut.Save()" >nul 2>&1
echo     ✓ 完成

:: 创建开始菜单快捷方式
echo [3/3] 创建开始菜单快捷方式...
set "STARTMENU=%APPDATA%\Microsoft\Windows\Start Menu\Programs\TodoList"
if not exist "%STARTMENU%" mkdir "%STARTMENU%"
powershell -Command "$WshShell = New-Object -comObject WScript.Shell; $Shortcut = $WshShell.CreateShortcut('%STARTMENU%\TodoList.lnk'); $Shortcut.TargetPath = '%INSTALL_DIR%\TodoList.exe'; $Shortcut.WorkingDirectory = '%INSTALL_DIR%'; $Shortcut.Save()" >nul 2>&1
echo     ✓ 完成

echo.
echo ========================================
echo    安装完成！
echo ========================================
echo.
echo 启动方式：
echo   - 桌面快捷方式
echo   - 开始菜单
echo   - 安装目录: %INSTALL_DIR%
echo.
echo 快捷键：Alt+T 唤出/隐藏
echo.
pause

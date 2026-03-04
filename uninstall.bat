@echo off
chcp 65001 >nul
echo ========================================
echo    TodoList 卸载程序
echo ========================================
echo.

set "INSTALL_DIR=%LOCALAPPDATA%\TodoList"

echo [1/3] 删除程序文件...
if exist "%INSTALL_DIR%" (
    rmdir /S /Q "%INSTALL_DIR%"
    echo     ✓ 已删除程序文件
) else (
    echo     ! 未找到安装目录
)

echo [2/3] 删除桌面快捷方式...
del /F /Q "%USERPROFILE%\Desktop\TodoList.lnk" >nul 2>&1
echo     ✓ 完成

echo [3/3] 删除开始菜单快捷方式...
set "STARTMENU=%APPDATA%\Microsoft\Windows\Start Menu\Programs\TodoList"
if exist "%STARTMENU%" (
    rmdir /S /Q "%STARTMENU%"
    echo     ✓ 完成
) else (
    echo     ! 未找到开始菜单快捷方式
)

echo.
echo ========================================
echo    卸载完成！
echo ========================================
echo.
pause

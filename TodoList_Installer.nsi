; TodoList 安装脚本
; 使用 NSIS 编译

!define PRODUCT_NAME "TodoList"
!define PRODUCT_VERSION "1.0"
!define PRODUCT_PUBLISHER "TodoList Team"
!define PRODUCT_EXE "TodoList.exe"

; 现代界面
!include "MUI2.nsh"

; 名称和输出
Name "${PRODUCT_NAME} ${PRODUCT_VERSION}"
OutFile "TodoList_安装程序.exe"
InstallDir "$LOCALAPPDATA\${PRODUCT_NAME}"
InstallDirRegKey HKCU "Software\${PRODUCT_NAME}" "InstallDir"
RequestExecutionLevel user

; 界面设置
!define MUI_ABORTWARNING
!define MUI_ICON "${NSISDIR}\Contrib\Graphics\Icons\modern-install.ico"
!define MUI_UNICON "${NSISDIR}\Contrib\Graphics\Icons\modern-uninstall.ico"

; 欢迎页面
!insertmacro MUI_PAGE_WELCOME

; 许可协议页面（可选）
; !insertmacro MUI_PAGE_LICENSE "LICENSE.txt"

; 安装目录页面
!insertmacro MUI_PAGE_DIRECTORY

; 安装页面
!insertmacro MUI_PAGE_INSTFILES

; 完成页面
!define MUI_FINISHPAGE_RUN "$INSTDIR\${PRODUCT_EXE}"
!define MUI_FINISHPAGE_RUN_TEXT "立即运行 TodoList"
!insertmacro MUI_PAGE_FINISH

; 卸载页面
!insertmacro MUI_UNPAGE_CONFIRM
!insertmacro MUI_UNPAGE_INSTFILES

; 语言
!insertmacro MUI_LANGUAGE "SimpChinese"

; 安装部分
Section "主程序" SecMain
    SetOutPath "$INSTDIR"
    
    ; 复制主程序
    File "dist\TodoList.exe"
    
    ; 创建数据目录
    CreateDirectory "$INSTDIR\data"
    CreateDirectory "$INSTDIR\config"
    
    ; 创建卸载程序
    WriteUninstaller "$INSTDIR\uninstall.exe"
    
    ; 注册表信息
    WriteRegStr HKCU "Software\${PRODUCT_NAME}" "InstallDir" "$INSTDIR"
    WriteRegStr HKCU "Software\${PRODUCT_NAME}" "Version" "${PRODUCT_VERSION}"
    
    ; 创建桌面快捷方式
    CreateShortcut "$DESKTOP\TodoList.lnk" "$INSTDIR\${PRODUCT_EXE}"
    
    ; 创建开始菜单快捷方式
    CreateDirectory "$SMPROGRAMS\${PRODUCT_NAME}"
    CreateShortcut "$SMPROGRAMS\${PRODUCT_NAME}\TodoList.lnk" "$INSTDIR\${PRODUCT_EXE}"
    CreateShortcut "$SMPROGRAMS\${PRODUCT_NAME}\卸载.lnk" "$INSTDIR\uninstall.exe"
SectionEnd

; 卸载部分
Section "Uninstall"
    ; 删除文件
    Delete "$INSTDIR\${PRODUCT_EXE}"
    Delete "$INSTDIR\uninstall.exe"
    
    ; 删除数据（可选，询问用户）
    MessageBox MB_YESNO "是否同时删除所有任务数据？$$\n(数据位于: $INSTDIR\data)" /SD IDNO IDYES delete_data IDNO skip_delete
    delete_data:
        RMDir /r "$INSTDIR\data"
        RMDir /r "$INSTDIR\config"
    skip_delete:
    
    ; 删除目录
    RMDir "$INSTDIR"
    
    ; 删除快捷方式
    Delete "$DESKTOP\TodoList.lnk"
    Delete "$SMPROGRAMS\${PRODUCT_NAME}\TodoList.lnk"
    Delete "$SMPROGRAMS\${PRODUCT_NAME}\卸载.lnk"
    RMDir "$SMPROGRAMS\${PRODUCT_NAME}"
    
    ; 删除注册表
    DeleteRegKey HKCU "Software\${PRODUCT_NAME}"
SectionEnd

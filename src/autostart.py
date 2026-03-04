#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Windows 开机自启管理
"""

import os
import sys
import winreg
from pathlib import Path


class AutoStartManager:
    """开机自启管理器"""
    
    REG_KEY = r"Software\Microsoft\Windows\CurrentVersion\Run"
    APP_NAME = "TodoList"
    
    @classmethod
    def get_executable_path(cls) -> str:
        """获取可执行文件路径"""
        if getattr(sys, 'frozen', False):
            # 打包后的 exe
            return sys.executable
        else:
            # 开发环境 - Python 脚本
            return sys.executable
    
    @classmethod
    def get_script_path(cls) -> str:
        """获取脚本路径（开发环境用）"""
        if getattr(sys, 'frozen', False):
            return sys.executable
        else:
            # 返回 main.py 的绝对路径
            base_dir = Path(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
            main_script = base_dir / "main.py"
            return str(main_script)
    
    @classmethod
    def enable(cls, start_hidden: bool = True) -> bool:
        """启用开机自启"""
        try:
            key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, cls.REG_KEY, 0, 
                                 winreg.KEY_WRITE)
            
            if getattr(sys, 'frozen', False):
                # 打包后的 exe，直接运行
                exe_path = cls.get_executable_path()
                value = f'"{exe_path}"'
            else:
                # 开发环境 - 使用 pythonw 运行（无窗口）
                pythonw = cls.get_executable_path().replace("python.exe", "pythonw.exe")
                script_path = cls.get_script_path()
                value = f'"{pythonw}" "{script_path}"'
            
            if start_hidden:
                value += " --hidden"
            
            winreg.SetValueEx(key, cls.APP_NAME, 0, winreg.REG_SZ, value)
            winreg.CloseKey(key)
            return True
        except Exception as e:
            print(f"启用开机自启失败: {e}")
            return False
    
    @classmethod
    def disable(cls) -> bool:
        """禁用开机自启"""
        try:
            key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, cls.REG_KEY, 0,
                                 winreg.KEY_WRITE)
            try:
                winreg.DeleteValue(key, cls.APP_NAME)
            except FileNotFoundError:
                pass  # 本来就不存在
            winreg.CloseKey(key)
            return True
        except Exception as e:
            print(f"禁用开机自启失败: {e}")
            return False
    
    @classmethod
    def is_enabled(cls) -> bool:
        """检查是否已启用开机自启"""
        try:
            key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, cls.REG_KEY, 0,
                                 winreg.KEY_READ)
            try:
                value, _ = winreg.QueryValueEx(key, cls.APP_NAME)
                winreg.CloseKey(key)
                return True
            except FileNotFoundError:
                winreg.CloseKey(key)
                return False
        except Exception:
            return False

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
全局热键管理 - 使用 keyboard 库实现更可靠的全局热键
"""

import threading
from PyQt6.QtCore import QObject, pyqtSignal


class HotkeyManager(QObject):
    """热键管理器 - 支持 Alt+T 快速记录、Alt+Shift+T 四象限模式"""
    
    # 信号
    quick_mode = pyqtSignal()      # Alt+T 唤出快速记录模式
    matrix_mode = pyqtSignal()     # Alt+Shift+T 唤出四象限模式
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.listener = None
        self._hotkey_thread = None
        self._running = False
        
    def register_hotkeys(self, hotkeys: dict = None):
        """
        注册热键
        - Alt+T: 快速记录模式
        - Alt+Shift+T: 四象限模式
        """
        self.unregister_all()
        
        try:
            import keyboard
            
            # 注册 Alt+T 热键 - 快速记录
            keyboard.add_hotkey('alt+t', self._on_quick_mode, suppress=False)
            print("热键已注册: Alt+T (快速记录)")
            
            # 注册 Alt+Shift+T 热键 - 四象限模式
            keyboard.add_hotkey('alt+shift+t', self._on_matrix_mode, suppress=False)
            print("热键已注册: Alt+Shift+T (四象限模式)")
            
            self._running = True
            
        except ImportError:
            print("警告: keyboard 库未安装，热键功能不可用")
        except Exception as e:
            print(f"注册热键失败: {e}")
    
    def _on_quick_mode(self):
        """快速记录模式热键回调"""
        print("Alt+T 被按下")
        self.quick_mode.emit()
    
    def _on_matrix_mode(self):
        """四象限模式热键回调"""
        print("Alt+Shift+T 被按下")
        self.matrix_mode.emit()
    
    def unregister_all(self):
        """注销所有热键"""
        try:
            import keyboard
            keyboard.clear_all_hotkeys()
            self._running = False
            print("热键已清除")
        except:
            pass
    
    def update_hotkeys(self, hotkeys: dict):
        """更新热键配置"""
        self.register_hotkeys(hotkeys)

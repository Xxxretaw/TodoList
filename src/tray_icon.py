#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
系统托盘图标
"""

from PyQt6.QtWidgets import QSystemTrayIcon, QMenu, QWidgetAction
from PyQt6.QtGui import QIcon, QAction
from PyQt6.QtCore import pyqtSignal


class TrayIcon(QSystemTrayIcon):
    """系统托盘图标类"""
    
    # 信号定义
    show_quick_mode = pyqtSignal()      # 显示快速记录
    show_matrix_mode = pyqtSignal()     # 显示四象限
    toggle_auto_start = pyqtSignal(bool)  # 切换开机自启
    quit_app = pyqtSignal()             # 退出应用
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.auto_start_enabled = False
        self._setup_menu()
        
    def _setup_menu(self):
        """设置右键菜单"""
        self.menu = QMenu()
        
        # 标题
        title_action = QAction("📝 TodoList", self.menu)
        title_action.setEnabled(False)
        self.menu.addAction(title_action)
        self.menu.addSeparator()
        
        # 快速记录
        self.quick_action = QAction("⚡ 快速记录", self.menu)
        self.quick_action.triggered.connect(self.show_quick_mode.emit)
        self.menu.addAction(self.quick_action)
        
        # 四象限
        self.matrix_action = QAction("📋 打开四象限", self.menu)
        self.matrix_action.triggered.connect(self.show_matrix_mode.emit)
        self.menu.addAction(self.matrix_action)
        
        self.menu.addSeparator()
        
        # 开机自启
        self.autostart_action = QAction("📌 开机自启", self.menu)
        self.autostart_action.setCheckable(True)
        self.autostart_action.triggered.connect(self._on_autostart_toggled)
        self.menu.addAction(self.autostart_action)
        
        self.menu.addSeparator()
        
        # 退出
        self.quit_action = QAction("❌ 退出", self.menu)
        self.quit_action.triggered.connect(self.quit_app.emit)
        self.menu.addAction(self.quit_action)
        
        # 设置菜单
        self.setContextMenu(self.menu)
        
        # 左键点击事件
        self.activated.connect(self._on_activated)
        
    def _on_activated(self, reason):
        """托盘图标被激活"""
        # QSystemTrayIcon.ActivationReason.Trigger = 1 (左键单击)
        if reason == QSystemTrayIcon.ActivationReason.Trigger:
            # 显示主窗口
            self.show_matrix_mode.emit()
    
    def _on_autostart_toggled(self, checked):
        """开机自启选项被切换"""
        self.auto_start_enabled = checked
        self.toggle_auto_start.emit(checked)
    
    def set_auto_start(self, enabled: bool):
        """设置开机自启状态显示"""
        self.auto_start_enabled = enabled
        self.autostart_action.setChecked(enabled)
    
    def show_notification(self, title: str, message: str, duration: int = 3000):
        """显示气泡通知"""
        self.showMessage(title, message, QSystemTrayIcon.MessageIcon.Information, duration)

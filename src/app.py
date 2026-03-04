#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
主应用类
"""

import sys
import os

from PyQt6.QtWidgets import QApplication, QMainWindow, QStackedWidget, QMessageBox
from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtGui import QFont, QFontDatabase, QIcon

from .storage import Storage, get_app_dir
from .models import AppSettings, Task
from .styles import get_theme
from .tray_icon import TrayIcon
from .hotkey_manager import HotkeyManager
from .autostart import AutoStartManager
from .quick_mode import QuickModeWidget
from .matrix_mode import MatrixModeWidget
from .settings_dialog import SettingsDialog


class TodoApp(QApplication):
    """TodoList 主应用"""
    
    def __init__(self, argv):
        super().__init__(argv)
        
        # 应用属性
        self.setApplicationName("TodoList")
        self.setApplicationDisplayName("TodoList")
        
        # 加载中文字体
        self._load_fonts()
        
        # 初始化存储
        # 1. 先从默认位置读取设置，获取数据目录配置
        default_storage = Storage(None)  # None 表示使用默认位置
        self.settings = default_storage.load_settings()
        
        # 2. 根据配置创建实际的 Storage（可能在自定义位置）
        self.storage = Storage(self.settings.data_directory)
        # 如果使用了自定义目录，需要重新加载该位置的设置
        if self.settings.data_directory:
            self.settings = self.storage.load_settings()
        
        # 3. 加载任务
        self.tasks = self.storage.load_tasks()
        
        # 窗口管理
        self.main_window = None
        self.current_mode = None
        
        # 系统托盘
        self.tray_icon = None
        
        # 热键管理
        self.hotkey_manager = HotkeyManager(self)
        self._setup_hotkeys()
        
        # 检查是否是开机自启启动
        self.start_hidden = "--hidden" in argv or (
            self.settings.start_with_system and self.settings.start_hidden
        )
        
        # 初始化 UI
        self._init_ui()
        
        # 应用浅色主题
        self.setStyleSheet(get_theme("light"))
        
        # 显示托盘图标
        self._init_tray()
        
        # 延迟显示主窗口
        if not self.start_hidden:
            QTimer.singleShot(100, self.show_matrix_mode)
    
    def _load_fonts(self):
        """加载字体"""
        font = QFont()
        font.setFamilies([
            "Microsoft YaHei",
            "PingFang SC",
            "Noto Sans CJK SC",
            "Source Han Sans SC",
            "WenQuanYi Micro Hei",
            "SimHei",
            "SimSun",
        ])
        font.setPointSize(10)
        font.setStyleHint(QFont.StyleHint.SansSerif)
        font.setHintingPreference(QFont.HintingPreference.PreferFullHinting)
        self.setFont(font)
    
    def _init_ui(self):
        """初始化界面"""
        self.main_window = QMainWindow()
        self.main_window.setObjectName("MainWindow")
        
        self.main_window.setWindowFlags(
            Qt.WindowType.Window |
            Qt.WindowType.WindowStaysOnTopHint
        )
        
        self.central_widget = QStackedWidget()
        self.main_window.setCentralWidget(self.central_widget)
        
        self.quick_mode = QuickModeWidget()
        self.quick_mode.task_added.connect(self._on_task_added)
        self.quick_mode.close_requested.connect(self.hide_window)
        self.quick_mode.switch_to_matrix.connect(self.show_matrix_mode)
        
        self.matrix_mode = MatrixModeWidget()
        self.matrix_mode.task_added.connect(self._on_task_added)
        self.matrix_mode.task_checked.connect(self._on_task_checked)
        self.matrix_mode.task_deleted.connect(self._on_task_deleted)
        self.matrix_mode.task_updated.connect(self._on_task_updated)
        self.matrix_mode.show_quick_mode.connect(self.show_quick_mode)
        self.matrix_mode.close_requested.connect(self.hide_window)
        self.matrix_mode.settings_btn.clicked.connect(self._show_settings)
        self.matrix_mode.quick_mode_btn.clicked.connect(self.show_quick_mode)
        
        self.matrix_mode.load_tasks(self.tasks)
        
        self.central_widget.addWidget(self.quick_mode)
        self.central_widget.addWidget(self.matrix_mode)
        
        self.main_window.setMinimumSize(900, 600)
        self.main_window.resize(1000, 700)
        
        self.main_window.installEventFilter(self)
    
    def _init_tray(self):
        """初始化系统托盘"""
        import os
        icon_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'assets', 'icon.png')
        
        if os.path.exists(icon_path):
            icon = QIcon(icon_path)
        else:
            from PyQt6.QtGui import QPainter, QColor, QBrush, QPixmap
            pixmap = QPixmap(64, 64)
            pixmap.fill(Qt.GlobalColor.transparent)
            painter = QPainter(pixmap)
            painter.setBrush(QBrush(QColor("#4F46E5")))
            painter.setPen(Qt.PenStyle.NoPen)
            painter.drawRoundedRect(8, 8, 48, 48, 12, 12)
            painter.setPen(QColor("white"))
            painter.setFont(QFont("Microsoft YaHei", 28, QFont.Weight.Bold))
            painter.drawText(pixmap.rect(), Qt.AlignmentFlag.AlignCenter, "T")
            painter.end()
            icon = QIcon(pixmap)
        
        self.setWindowIcon(icon)
        
        self.tray_icon = TrayIcon(self.main_window)
        self.tray_icon.setIcon(icon)
        self.tray_icon.setToolTip("TodoList - 点击显示")
        
        self.tray_icon.show_quick_mode.connect(self.show_quick_mode)
        self.tray_icon.show_matrix_mode.connect(self.show_matrix_mode)
        self.tray_icon.toggle_auto_start.connect(self._on_tray_autostart)
        self.tray_icon.quit_app.connect(self.quit)
        
        self.tray_icon.set_auto_start(AutoStartManager.is_enabled())
        
        self.tray_icon.show()
    
    def _setup_hotkeys(self):
        """设置热键"""
        self.hotkey_manager.register_hotkeys()
        self.hotkey_manager.quick_mode.connect(self.show_quick_mode)
        self.hotkey_manager.matrix_mode.connect(self.show_matrix_mode)
    
    def _toggle_window(self):
        """切换窗口显示/隐藏"""
        if self.main_window.isVisible():
            self.hide_window()
        else:
            self.show_matrix_mode()
    
    def show_quick_mode(self):
        """显示快速记录模式"""
        self.current_mode = "quick"
        self.central_widget.setCurrentWidget(self.quick_mode)
        
        self.main_window.setMinimumSize(420, 220)
        self.main_window.resize(440, 240)
        self.main_window.setWindowFlags(
            Qt.WindowType.FramelessWindowHint |
            Qt.WindowType.WindowStaysOnTopHint
        )
        self.main_window.show()
        
        self._position_window()
        self.quick_mode.focus_input()
        
        self.main_window.activateWindow()
        self.main_window.raise_()
    
    def show_matrix_mode(self):
        """显示四象限模式"""
        self.current_mode = "matrix"
        self.central_widget.setCurrentWidget(self.matrix_mode)
        
        self.main_window.setMinimumSize(800, 500)
        self.main_window.resize(1000, 700)
        self.main_window.setWindowFlags(
            Qt.WindowType.Window |
            Qt.WindowType.WindowStaysOnTopHint |
            Qt.WindowType.WindowCloseButtonHint
        )
        self.main_window.show()
        
        self._position_window()
        self.matrix_mode.load_tasks(self.tasks)
        
        self.main_window.activateWindow()
        self.main_window.raise_()
    
    def hide_window(self):
        """隐藏窗口到托盘"""
        self.main_window.hide()
    
    def _position_window(self):
        """根据设置定位窗口"""
        screen = self.primaryScreen().geometry()
        window = self.main_window.geometry()
        
        margin = 20
        
        if self.settings.window_position == "top-left":
            x = margin
            y = margin
        elif self.settings.window_position == "top-right":
            x = screen.width() - window.width() - margin
            y = margin
        else:
            x = (screen.width() - window.width()) // 2
            y = (screen.height() - window.height()) // 2
        
        self.main_window.move(x, y)
    
    def _on_task_added(self, task: Task):
        """任务被添加"""
        self.tasks.append(task)
        self.storage.save_tasks(self.tasks)
        self.matrix_mode.add_task(task)
    
    def _on_task_checked(self, task_id: str, checked: bool):
        """任务状态变化"""
        for task in self.tasks:
            if task.id == task_id:
                if checked:
                    task.complete()
                else:
                    task.restore()
                break
        
        self.storage.save_tasks(self.tasks)
    
    def _on_task_deleted(self, task_id: str):
        """任务被删除"""
        self.tasks = [t for t in self.tasks if t.id != task_id]
        self.storage.save_tasks(self.tasks)
    
    def _on_task_updated(self, task: Task):
        """任务被更新"""
        for i, t in enumerate(self.tasks):
            if t.id == task.id:
                self.tasks[i] = task
                break
        self.storage.save_tasks(self.tasks)
    
    def _show_settings(self):
        """显示设置对话框"""
        dialog = SettingsDialog(self.settings, self.storage, self.main_window)
        dialog.settings_changed.connect(self._on_settings_changed)
        dialog.data_dir_changed.connect(self._on_data_dir_changed)
        dialog.exec()
    
    def _on_settings_changed(self):
        """设置已更改"""
        self.settings = self.storage.load_settings()
        self.tray_icon.set_auto_start(AutoStartManager.is_enabled())
    
    def _on_data_dir_changed(self, new_dir: str):
        """数据目录已更改"""
        # 数据目录变更需要重启应用才能生效
        pass
    
    def _on_tray_autostart(self, enabled: bool):
        """托盘开机自启切换"""
        if enabled:
            AutoStartManager.enable(self.settings.start_hidden)
        else:
            AutoStartManager.disable()
        
        self.settings.start_with_system = enabled
        self.storage.save_settings(self.settings)
    
    def eventFilter(self, obj, event):
        """事件过滤"""
        if (obj == self.main_window and 
            event.type() == event.Type.WindowDeactivate and
            self.settings.auto_hide and
            self.main_window.isVisible()):
            
            QTimer.singleShot(100, self._check_and_hide)
        
        return super().eventFilter(obj, event)
    
    def _check_and_hide(self):
        """检查并隐藏窗口"""
        if not QApplication.activeWindow() or not QApplication.activeWindow().isVisible():
            self.hide_window()
    
    def quit(self):
        """退出应用"""
        self.hotkey_manager.unregister_all()
        
        if self.tray_icon:
            self.tray_icon.hide()
        
        super().quit()

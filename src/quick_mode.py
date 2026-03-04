#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
快速记录模式
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLineEdit, 
    QPushButton, QLabel, QComboBox, QFrame, QSizePolicy
)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QKeyEvent

from .models import Task


class QuickModeWidget(QFrame):
    """快速记录模式组件"""
    
    task_added = pyqtSignal(Task)  # 任务添加信号
    close_requested = pyqtSignal()  # 关闭请求
    switch_to_matrix = pyqtSignal()  # 切换到四象限模式
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("Card")
        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint |
            Qt.WindowType.WindowStaysOnTopHint
        )
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        
        self._setup_ui()
        self._setup_style()
        
    def _setup_ui(self):
        """设置界面 - 优化布局"""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 15, 20, 15)
        layout.setSpacing(12)
        
        # 标题栏：标题 + 四象限按钮 + 关闭按钮
        title_layout = QHBoxLayout()
        title_layout.setSpacing(10)
        
        self.title_label = QLabel("⚡ 快速记录")
        self.title_label.setStyleSheet("font-size: 16px; font-weight: 600;")
        title_layout.addWidget(self.title_label)
        
        title_layout.addStretch()
        
        # 切换到四象限按钮 - 挪到标题行
        self.switch_btn = QPushButton("📋")
        self.switch_btn.setObjectName("EmojiButton")
        self.switch_btn.setSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        self.switch_btn.clicked.connect(self._on_switch_to_matrix)
        title_layout.addWidget(self.switch_btn)
        
        # 关闭按钮 - 使用 EmojiButton 风格
        self.close_btn = QPushButton("✕")
        self.close_btn.setObjectName("EmojiButton")
        self.close_btn.setSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        self.close_btn.clicked.connect(self.close_requested.emit)
        title_layout.addWidget(self.close_btn)
        
        layout.addLayout(title_layout)
        
        # 输入框 - 单行，Enter直接提交
        self.input_field = QLineEdit()
        self.input_field.setPlaceholderText("输入任务，按Enter添加")
        self.input_field.setMinimumWidth(360)
        self.input_field.returnPressed.connect(self._on_add_task)
        layout.addWidget(self.input_field)
        
        # 选项区域 - 下拉选框 + 添加按钮（同一行）
        options_layout = QHBoxLayout()
        options_layout.setSpacing(10)
        
        # 优先级下拉选框
        self.priority_combo = QComboBox()
        self.priority_combo.addItems(["重要且紧急", "紧急不重要", "不重要不紧急"])
        self.priority_combo.setFixedWidth(150)
        options_layout.addWidget(self.priority_combo)
        
        options_layout.addStretch()
        
        # 添加按钮 - 挪到和下拉选框同一行
        self.add_btn = QPushButton("➕")
        self.add_btn.setObjectName("EmojiButton")
        self.add_btn.setSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        self.add_btn.clicked.connect(self._on_add_task)
        options_layout.addWidget(self.add_btn)
        
        layout.addLayout(options_layout)
        
        self.setLayout(layout)
        
    def _setup_style(self):
        """设置样式 - 关闭按钮已使用 EmojiButton 样式"""
        pass
    
    def _on_switch_to_matrix(self):
        """切换到四象限模式"""
        self.switch_to_matrix.emit()
    
    def _on_add_task(self):
        """添加任务"""
        content = self.input_field.text().strip()
        if not content:
            return
        
        # 根据下拉选框设置优先级
        priority = self.priority_combo.currentText()
        if priority == "重要且紧急":
            is_important, is_urgent = True, True
        elif priority == "紧急不重要":
            is_important, is_urgent = False, True
        else:  # 不重要不紧急
            is_important, is_urgent = False, False
        
        task = Task(
            content=content,
            is_important=is_important,
            is_urgent=is_urgent
        )
        task.update_quadrant()
        
        # 发送信号
        self.task_added.emit(task)
        
        # 清空输入，保持勾选状态（方便连续添加）
        self.input_field.clear()
        self.input_field.setFocus()
    
    def focus_input(self):
        """聚焦到输入框"""
        self.input_field.setFocus()
        self.input_field.selectAll()
    
    def selectAll(self):
        """全选文本"""
        self.input_field.selectAll()
    
    def clear(self):
        """清空输入"""
        self.input_field.clear()
        self.priority_combo.setCurrentIndex(0)
    
    def keyPressEvent(self, event: QKeyEvent):
        """键盘事件 - Esc隐藏，Enter提交由QLineEdit处理"""
        if event.key() == Qt.Key.Key_Escape:
            self.close_requested.emit()
        else:
            super().keyPressEvent(event)
    
    def showEvent(self, event):
        """显示事件"""
        super().showEvent(event)
        self.focus_input()

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
四象限模式（清晰查阅模式）
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
    QScrollArea, QFrame, QPushButton, QLineEdit,
    QComboBox, QCheckBox, QMenu, QDialog, QTextEdit, QApplication,
    QSizePolicy
)
from PyQt6.QtCore import Qt, pyqtSignal, QSize
from PyQt6.QtGui import QMouseEvent, QContextMenuEvent, QKeyEvent

from .models import Task, Quadrant


class TaskItemWidget(QFrame):
    """任务项组件 - 支持拖拽"""
    
    checked_changed = pyqtSignal(str, bool)  # task_id, checked
    double_clicked = pyqtSignal(str)  # task_id
    delete_requested = pyqtSignal(str)  # task_id
    restore_requested = pyqtSignal(str)  # task_id (从已完成恢复)
    
    def __init__(self, task: Task, parent=None):
        super().__init__(parent)
        self.task_id = task.id
        self.is_completed = task.is_completed
        self.setObjectName("TaskItem")
        
        # 启用拖拽
        self.setAcceptDrops(False)
        
        self._setup_ui(task)
    
    def _setup_ui(self, task: Task):
        """设置界面"""
        layout = QHBoxLayout(self)
        layout.setContentsMargins(10, 8, 10, 8)
        layout.setSpacing(10)
        
        # 复选框
        self.checkbox = QCheckBox()
        self.checkbox.setChecked(task.is_completed)
        self.checkbox.stateChanged.connect(self._on_checked_changed)
        layout.addWidget(self.checkbox)
        
        # 任务内容
        self.content_label = QLabel(task.content)
        self.content_label.setWordWrap(True)
        if task.is_completed:
            self.content_label.setStyleSheet("text-decoration: line-through; opacity: 0.6;")
        layout.addWidget(self.content_label, 1)
        
        # 操作按钮区域 - 使用简洁符号
        btn_layout = QHBoxLayout()
        btn_layout.setSpacing(4)
        
        # 已完成任务显示恢复按钮 - 使用 EmojiButton 样式
        if task.is_completed:
            self.restore_btn = QPushButton("↩️")
            self.restore_btn.setObjectName("EmojiButton")
            self.restore_btn.setSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
            self.restore_btn.clicked.connect(lambda: self.restore_requested.emit(self.task_id))
            btn_layout.addWidget(self.restore_btn)
        
        # 删除按钮 - 使用 EmojiButton 样式
        self.delete_btn = QPushButton("🗑️")
        self.delete_btn.setObjectName("EmojiButton")
        self.delete_btn.setSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        self.delete_btn.clicked.connect(lambda: self.delete_requested.emit(self.task_id))
        btn_layout.addWidget(self.delete_btn)
        
        layout.addLayout(btn_layout)
        
        self.setLayout(layout)
        
        # 设置固定宽度策略
        self.setSizePolicy(
            QSizePolicy.Policy.Expanding,
            QSizePolicy.Policy.Fixed
        )
    
    def mousePressEvent(self, event):
        """鼠标按下开始拖拽"""
        if event.button() == Qt.MouseButton.LeftButton:
            # 不拦截复选框的点击
            if self.checkbox.geometry().contains(event.pos()):
                super().mousePressEvent(event)
                return
            
            from PyQt6.QtCore import QMimeData
            from PyQt6.QtGui import QDrag
            
            mime_data = QMimeData()
            mime_data.setText(self.task_id)
            
            drag = QDrag(self)
            drag.setMimeData(mime_data)
            
            # 执行拖拽
            drag.exec(Qt.DropAction.MoveAction)
        else:
            super().mousePressEvent(event)
    
    def _on_checked_changed(self, state):
        """复选框状态变化"""
        checked = state == Qt.CheckState.Checked.value
        self.checked_changed.emit(self.task_id, checked)
        if checked:
            self.content_label.setStyleSheet("text-decoration: line-through; opacity: 0.6;")
        else:
            self.content_label.setStyleSheet("")
    
    def mouseDoubleClickEvent(self, event: QMouseEvent):
        """双击事件"""
        if event.button() == Qt.MouseButton.LeftButton:
            self.double_clicked.emit(self.task_id)
        super().mouseDoubleClickEvent(event)
    
    def contextMenuEvent(self, event: QContextMenuEvent):
        """右键菜单"""
        menu = QMenu(self)
        
        if self.is_completed:
            restore_action = menu.addAction("恢复任务")
            restore_action.triggered.connect(lambda: self.restore_requested.emit(self.task_id))
        
        delete_action = menu.addAction("删除任务")
        delete_action.triggered.connect(lambda: self.delete_requested.emit(self.task_id))
        
        menu.exec(event.globalPos())


class QuadrantWidget(QFrame):
    """象限组件 - 支持拖放"""
    
    task_moved = pyqtSignal(str, str)  # task_id, new_quadrant
    task_checked = pyqtSignal(str, bool)  # task_id, checked
    task_deleted = pyqtSignal(str)  # task_id
    task_restored = pyqtSignal(str)  # task_id
    
    def __init__(self, quadrant: Quadrant, title: str, color: str, parent=None):
        super().__init__(parent)
        self.quadrant = quadrant
        self.title = title
        self.color = color
        self.task_widgets = {}  # task_id -> widget
        
        self.setObjectName("Card")
        self.setMinimumWidth(180)
        self._setup_ui()
        
        # 启用拖放接收
        self.setAcceptDrops(True)
    
    def _setup_ui(self):
        """设置界面"""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(15, 15, 15, 15)
        layout.setSpacing(10)
        
        # 标题
        title_layout = QHBoxLayout()
        title_layout.setSpacing(6)
        
        # 颜色指示点
        color_dot = QLabel("●")
        color_dot.setStyleSheet(f"color: {self.color}; font-size: 16px;")
        title_layout.addWidget(color_dot)
        
        self.title_label = QLabel(self.title)
        self.title_label.setObjectName(f"QuadrantTitle_{self.quadrant.value}")
        self.title_label.setStyleSheet(f"color: {self.color}; font-size: 14px;")
        title_layout.addWidget(self.title_label)
        
        # 任务计数
        self.count_label = QLabel("(0)")
        self.count_label.setObjectName("SecondaryText")
        self.count_label.setStyleSheet("font-size: 12px;")
        title_layout.addWidget(self.count_label)
        
        title_layout.addStretch()
        layout.addLayout(title_layout)
        
        # 分隔线
        line = QFrame()
        line.setFrameShape(QFrame.Shape.HLine)
        line.setStyleSheet(f"background-color: {self.color}; opacity: 0.3;")
        line.setFixedHeight(2)
        layout.addWidget(line)
        
        # 任务列表区域
        self.scroll_area = QScrollArea()
        self.scroll_area.setWidgetResizable(True)
        self.scroll_area.setFrameShape(QFrame.Shape.NoFrame)
        self.scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        
        self.tasks_container = QWidget()
        self.tasks_layout = QVBoxLayout(self.tasks_container)
        self.tasks_layout.setContentsMargins(0, 5, 0, 5)
        self.tasks_layout.setSpacing(8)
        self.tasks_layout.addStretch()
        
        self.scroll_area.setWidget(self.tasks_container)
        layout.addWidget(self.scroll_area)
        
        self.setLayout(layout)
    
    def add_task(self, task: Task):
        """添加任务"""
        if task.id in self.task_widgets:
            return
        
        task_widget = TaskItemWidget(task)
        task_widget.checked_changed.connect(self.task_checked.emit)
        task_widget.double_clicked.connect(self._on_task_edit)
        task_widget.delete_requested.connect(self.task_deleted.emit)
        task_widget.restore_requested.connect(self.task_restored.emit)
        
        # 插入到 stretch 之前
        self.tasks_layout.insertWidget(
            self.tasks_layout.count() - 1, 
            task_widget
        )
        
        self.task_widgets[task.id] = task_widget
        self._update_count()
    
    def remove_task(self, task_id: str):
        """移除任务"""
        if task_id in self.task_widgets:
            widget = self.task_widgets.pop(task_id)
            widget.deleteLater()
            self._update_count()
    
    def clear_tasks(self):
        """清空所有任务"""
        for widget in self.task_widgets.values():
            widget.deleteLater()
        self.task_widgets.clear()
        self._update_count()
    
    def update_task(self, task: Task):
        """更新任务显示"""
        if task.id in self.task_widgets:
            # 移除旧的任务项
            self.remove_task(task.id)
            # 重新添加
            self.add_task(task)
    
    def _update_count(self):
        """更新任务计数"""
        count = len(self.task_widgets)
        self.count_label.setText(f"({count})")
    
    def _on_task_edit(self, task_id: str):
        """双击编辑任务"""
        # 可以在这里实现编辑对话框
        pass
    
    # 拖放事件处理
    def dragEnterEvent(self, event):
        """拖拽进入"""
        if event.mimeData().hasText():
            event.acceptProposedAction()
            self.setStyleSheet(f"QFrame#Card {{ border: 2px dashed {self.color}; }}")
    
    def dragLeaveEvent(self, event):
        """拖拽离开"""
        self.setStyleSheet("")
    
    def dropEvent(self, event):
        """放置事件"""
        self.setStyleSheet("")
        task_id = event.mimeData().text()
        if task_id:
            self.task_moved.emit(task_id, self.quadrant.value)
        event.acceptProposedAction()


class MatrixModeWidget(QWidget):
    """四象限模式主组件"""
    
    task_added = pyqtSignal(Task)
    task_updated = pyqtSignal(Task)
    task_checked = pyqtSignal(str, bool)  # task_id, checked
    task_deleted = pyqtSignal(str)  # task_id
    show_quick_mode = pyqtSignal()
    close_requested = pyqtSignal()
    
    def _on_quick_add(self):
        """快速添加任务"""
        content = self.quick_input.text().strip()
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
        
        from .models import Task
        task = Task(
            content=content,
            is_important=is_important,
            is_urgent=is_urgent
        )
        task.update_quadrant()
        
        # 添加任务
        self.tasks[task.id] = task
        if task.quadrant in self.quadrants:
            self.quadrants[task.quadrant].add_task(task)
        
        # 清空输入
        self.quick_input.clear()
        self.quick_input.setFocus()
        
        # 发送信号
        self.task_added.emit(task)
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("MainWindow")
        
        self.quadrants = {}  # quadrant -> QuadrantWidget
        self.tasks = {}  # task_id -> Task
        
        self._setup_ui()
    
    def _setup_ui(self):
        """设置界面 - 添加任务在上方"""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(15, 15, 15, 15)
        layout.setSpacing(12)
        
        # ========== 顶部工具栏：设置 + 标题 ==========
        top_bar = QHBoxLayout()
        top_bar.setSpacing(10)
        
        # 标题
        title_label = QLabel("任务管理")
        title_label.setStyleSheet("font-size: 16px; font-weight: bold; color: #6B7280;")
        top_bar.addWidget(title_label)
        
        top_bar.addStretch()
        
        # 跳转到快速记录按钮 - 使用 EmojiButton 样式，和快速记录中的四象限按钮相同图标
        self.quick_mode_btn = QPushButton("⚡")
        self.quick_mode_btn.setObjectName("EmojiButton")
        self.quick_mode_btn.setSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        top_bar.addWidget(self.quick_mode_btn)
        
        # 设置按钮 - 使用 EmojiButton 样式
        self.settings_btn = QPushButton("⚙️")
        self.settings_btn.setObjectName("EmojiButton")
        self.settings_btn.setSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        top_bar.addWidget(self.settings_btn)
        
        layout.addLayout(top_bar)
        
        # ========== 添加任务区域 ==========
        add_task_group = QFrame()
        add_task_group.setObjectName("Card")
        add_task_layout = QHBoxLayout(add_task_group)
        add_task_layout.setSpacing(10)
        add_task_layout.setContentsMargins(12, 10, 12, 10)
        
        # 输入框 - 样式由QSS控制
        self.quick_input = QLineEdit()
        self.quick_input.setPlaceholderText("输入任务...")
        self.quick_input.returnPressed.connect(self._on_quick_add)
        add_task_layout.addWidget(self.quick_input, 1)
        
        # 优先级下拉选框
        self.priority_combo = QComboBox()
        self.priority_combo.addItems(["重要且紧急", "紧急不重要", "不重要不紧急"])
        self.priority_combo.setFixedWidth(140)
        add_task_layout.addWidget(self.priority_combo)
        
        # 添加按钮 - 使用 EmojiButton 样式
        self.add_btn = QPushButton("✓")
        self.add_btn.setObjectName("EmojiButton")
        self.add_btn.setSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        self.add_btn.clicked.connect(self._on_quick_add)
        add_task_layout.addWidget(self.add_btn)
        
        layout.addWidget(add_task_group)
        
        # ========== 中间：四象限网格 ==========
        quadrants_layout = QHBoxLayout()
        quadrants_layout.setSpacing(12)
        
        # 左列：Q1 + Q3
        left_column = QVBoxLayout()
        left_column.setSpacing(12)
        
        self.quadrant_q1 = QuadrantWidget(
            Quadrant.Q1_IMPORTANT_URGENT,
            "重要且紧急",
            "#B89090"
        )
        self.quadrant_q1.task_checked.connect(self._on_task_checked)
        self.quadrant_q1.task_deleted.connect(self._on_task_deleted)
        self.quadrant_q1.task_restored.connect(self._on_task_restored)
        self.quadrant_q1.task_moved.connect(self._on_task_moved)
        left_column.addWidget(self.quadrant_q1, 1)
        
        self.quadrant_q3 = QuadrantWidget(
            Quadrant.Q3_NOT_IMPORTANT_NOT_URGENT,
            "不重要不紧急",
            "#90A0B8"
        )
        self.quadrant_q3.task_checked.connect(self._on_task_checked)
        self.quadrant_q3.task_deleted.connect(self._on_task_deleted)
        self.quadrant_q3.task_moved.connect(self._on_task_moved)
        left_column.addWidget(self.quadrant_q3, 1)
        
        quadrants_layout.addLayout(left_column, 1)
        
        # 右列：Q2 + Q4
        right_column = QVBoxLayout()
        right_column.setSpacing(12)
        
        self.quadrant_q2 = QuadrantWidget(
            Quadrant.Q2_URGENT_NOT_IMPORTANT,
            "紧急不重要",
            "#B8A890"
        )
        self.quadrant_q2.task_checked.connect(self._on_task_checked)
        self.quadrant_q2.task_deleted.connect(self._on_task_deleted)
        self.quadrant_q2.task_moved.connect(self._on_task_moved)
        right_column.addWidget(self.quadrant_q2, 1)
        
        self.quadrant_q4 = QuadrantWidget(
            Quadrant.Q4_COMPLETED,
            "已完成",
            "#90B8A0"
        )
        self.quadrant_q4.task_checked.connect(self._on_task_checked)
        self.quadrant_q4.task_deleted.connect(self._on_task_deleted)
        self.quadrant_q4.task_restored.connect(self._on_task_restored)
        self.quadrant_q4.task_moved.connect(self._on_task_moved)
        right_column.addWidget(self.quadrant_q4, 1)
        
        quadrants_layout.addLayout(right_column, 1)
        
        layout.addLayout(quadrants_layout, 1)
        
        self.setLayout(layout)
        
        # 保存象限引用
        self.quadrants = {
            Quadrant.Q1_IMPORTANT_URGENT.value: self.quadrant_q1,
            Quadrant.Q2_URGENT_NOT_IMPORTANT.value: self.quadrant_q2,
            Quadrant.Q3_NOT_IMPORTANT_NOT_URGENT.value: self.quadrant_q3,
            Quadrant.Q4_COMPLETED.value: self.quadrant_q4,
        }
    
    def load_tasks(self, tasks: list):
        """加载任务列表"""
        # 清空现有任务
        for q in self.quadrants.values():
            q.clear_tasks()
        
        self.tasks = {}
        
        # 添加任务到对应象限
        for task in tasks:
            self.tasks[task.id] = task
            if task.quadrant in self.quadrants:
                self.quadrants[task.quadrant].add_task(task)
    
    def add_task(self, task: Task):
        """添加新任务"""
        self.tasks[task.id] = task
        if task.quadrant in self.quadrants:
            self.quadrants[task.quadrant].add_task(task)
    
    def _on_task_checked(self, task_id: str, checked: bool):
        """任务复选框状态变化"""
        if task_id in self.tasks:
            task = self.tasks[task_id]
            
            # 从原象限移除
            if task.quadrant in self.quadrants:
                self.quadrants[task.quadrant].remove_task(task_id)
            
            # 更新状态
            if checked:
                task.complete()
            else:
                task.restore()
            
            # 添加到新象限
            if task.quadrant in self.quadrants:
                self.quadrants[task.quadrant].add_task(task)
            
            # 发送更新信号
            self.task_updated.emit(task)
    
    def _on_task_deleted(self, task_id: str):
        """删除任务"""
        if task_id in self.tasks:
            task = self.tasks.pop(task_id)
            if task.quadrant in self.quadrants:
                self.quadrants[task.quadrant].remove_task(task_id)
            self.task_deleted.emit(task_id)
    
    def _on_task_restored(self, task_id: str):
        """恢复任务"""
        if task_id in self.tasks:
            task = self.tasks[task_id]
            
            # 从 Q4 移除
            self.quadrant_q4.remove_task(task_id)
            
            # 恢复状态
            task.restore()
            
            # 添加到对应象限
            if task.quadrant in self.quadrants:
                self.quadrants[task.quadrant].add_task(task)
            
            self.task_updated.emit(task)
    
    def _on_task_moved(self, task_id: str, new_quadrant: str):
        """任务被拖动到新象限"""
        if task_id in self.tasks:
            task = self.tasks[task_id]
            old_quadrant = task.quadrant
            
            # 如果象限没变，不处理
            if old_quadrant == new_quadrant:
                return
            
            # 从原象限移除
            if old_quadrant in self.quadrants:
                self.quadrants[old_quadrant].remove_task(task_id)
            
            # 更新任务象限属性
            task.quadrant = new_quadrant
            
            # 根据象限更新重要/紧急状态
            if new_quadrant == Quadrant.Q1_IMPORTANT_URGENT.value:
                task.is_important = True
                task.is_urgent = True
                task.is_completed = False
            elif new_quadrant == Quadrant.Q2_URGENT_NOT_IMPORTANT.value:
                task.is_important = False
                task.is_urgent = True
                task.is_completed = False
            elif new_quadrant == Quadrant.Q3_NOT_IMPORTANT_NOT_URGENT.value:
                task.is_important = False
                task.is_urgent = False
                task.is_completed = False
            elif new_quadrant == Quadrant.Q4_COMPLETED.value:
                task.is_completed = True
            
            # 添加到新象限
            if new_quadrant in self.quadrants:
                self.quadrants[new_quadrant].add_task(task)
            
            # 发送更新信号
            self.task_updated.emit(task)
    
    def _on_search(self, text: str):
        """搜索过滤"""
        text = text.lower()
        for task_id, task in self.tasks.items():
            # 找到任务所在的象限
            quadrant_widget = None
            for q in self.quadrants.values():
                if task_id in q.task_widgets:
                    quadrant_widget = q
                    break
            
            if quadrant_widget:
                widget = quadrant_widget.task_widgets.get(task_id)
                if widget:
                    if text and text not in task.content.lower():
                        widget.hide()
                    else:
                        widget.show()
    
    def keyPressEvent(self, event: QKeyEvent):
        """键盘事件"""
        if event.key() == Qt.Key.Key_Escape:
            self.close_requested.emit()
        else:
            super().keyPressEvent(event)

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
设置对话框
"""

from PyQt6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QLabel, 
    QPushButton, QCheckBox, QGroupBox,
    QMessageBox, QFileDialog, QComboBox,
    QLineEdit
)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QKeyEvent
from pathlib import Path

from .models import AppSettings
from .storage import Storage, get_app_dir
from .autostart import AutoStartManager


class SettingsDialog(QDialog):
    """设置对话框"""
    
    settings_changed = pyqtSignal()
    data_dir_changed = pyqtSignal(str)
    
    def __init__(self, settings: AppSettings, storage: Storage, parent=None):
        super().__init__(parent)
        self.settings = settings
        self.storage = storage
        
        self.setWindowTitle("设置")
        self.setMinimumWidth(500)
        self.setObjectName("MainWindow")
        
        self._setup_ui()
        self._load_settings()
    
    def _setup_ui(self):
        """设置界面"""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)
        
        # 快捷键提示
        hotkey_tip = QLabel("快捷键: Alt+T 唤出快速记录")
        hotkey_tip.setStyleSheet("color: #6B7280; font-weight: 500; padding: 10px;")
        layout.addWidget(hotkey_tip)
        
        # 通用设置组
        general_group = QGroupBox("通用设置")
        general_layout = QVBoxLayout(general_group)
        
        # 窗口位置
        position_layout = QHBoxLayout()
        position_layout.addWidget(QLabel("窗口默认位置:"))
        self.position_combo = QComboBox()
        self.position_combo.addItems(["屏幕中央", "左上角", "右上角"])
        self.position_combo.setCurrentText("屏幕中央")
        position_layout.addWidget(self.position_combo)
        position_layout.addStretch()
        general_layout.addLayout(position_layout)
        
        # 开机自启
        self.autostart_check = QCheckBox("开机自动启动")
        self.autostart_check.toggled.connect(self._on_autostart_changed)
        general_layout.addWidget(self.autostart_check)
        
        # 启动时隐藏
        self.start_hidden_check = QCheckBox("启动后自动隐藏到托盘")
        general_layout.addWidget(self.start_hidden_check)
        
        # 失焦隐藏
        self.autohide_check = QCheckBox("失去焦点自动隐藏")
        general_layout.addWidget(self.autohide_check)
        
        layout.addWidget(general_group)
        
        # 数据存储组
        data_group = QGroupBox("数据存储")
        data_layout = QVBoxLayout(data_group)
        
        # 当前数据路径
        path_layout = QHBoxLayout()
        path_layout.addWidget(QLabel("当前位置:"))
        
        self.data_path_edit = QLineEdit()
        self.data_path_edit.setReadOnly(True)
        path_layout.addWidget(self.data_path_edit, 1)
        
        data_layout.addLayout(path_layout)
        
        # 说明
        path_tip = QLabel("修改存储位置后，应用将使用新位置读写数据。\n如需迁移旧数据，请手动复制到新位置。")
        path_tip.setStyleSheet("color: #6B7280; font-size: 12px;")
        data_layout.addWidget(path_tip)
        
        # 按钮
        btn_layout = QHBoxLayout()
        
        self.browse_btn = QPushButton("修改位置...")
        self.browse_btn.setObjectName("SecondaryButton")
        self.browse_btn.clicked.connect(self._change_data_dir)
        btn_layout.addWidget(self.browse_btn)
        
        self.default_btn = QPushButton("恢复默认")
        self.default_btn.setObjectName("SecondaryButton")
        self.default_btn.clicked.connect(self._reset_to_default)
        btn_layout.addWidget(self.default_btn)
        
        btn_layout.addStretch()
        data_layout.addLayout(btn_layout)
        
        layout.addWidget(data_group)
        
        # 数据管理组
        manage_group = QGroupBox("数据管理")
        manage_layout = QVBoxLayout(manage_group)
        
        btn_layout2 = QHBoxLayout()
        
        self.export_btn = QPushButton("导出数据")
        self.export_btn.setObjectName("SecondaryButton")
        self.export_btn.clicked.connect(self._export_data)
        btn_layout2.addWidget(self.export_btn)
        
        self.import_btn = QPushButton("导入数据")
        self.import_btn.setObjectName("SecondaryButton")
        self.import_btn.clicked.connect(self._import_data)
        btn_layout2.addWidget(self.import_btn)
        
        self.clear_btn = QPushButton("清空所有")
        self.clear_btn.setObjectName("SecondaryButton")
        self.clear_btn.setStyleSheet("color: #EF4444;")
        self.clear_btn.clicked.connect(self._clear_all)
        btn_layout2.addWidget(self.clear_btn)
        
        manage_layout.addLayout(btn_layout2)
        layout.addWidget(manage_group)
        
        layout.addStretch()
        
        # 底部按钮
        bottom_layout = QHBoxLayout()
        bottom_layout.addStretch()
        
        self.cancel_btn = QPushButton("取消")
        self.cancel_btn.setObjectName("SecondaryButton")
        self.cancel_btn.clicked.connect(self.reject)
        bottom_layout.addWidget(self.cancel_btn)
        
        self.save_btn = QPushButton("保存")
        self.save_btn.clicked.connect(self._save_settings)
        bottom_layout.addWidget(self.save_btn)
        
        layout.addLayout(bottom_layout)
        
        self.setLayout(layout)
    
    def _load_settings(self):
        """加载当前设置"""
        position_map = {
            "center": "屏幕中央",
            "top-left": "左上角",
            "top-right": "右上角"
        }
        self.position_combo.setCurrentText(position_map.get(self.settings.window_position, "屏幕中央"))
        
        self.autostart_check.setChecked(AutoStartManager.is_enabled())
        self.start_hidden_check.setChecked(self.settings.start_hidden)
        self.autohide_check.setChecked(self.settings.auto_hide)
        
        self._update_path_display()
    
    def _update_path_display(self):
        """更新路径显示"""
        current_dir = self.storage.get_current_data_dir()
        is_custom = self.storage.is_using_custom_dir()
        
        if is_custom:
            self.data_path_edit.setText(f"{current_dir} (自定义)")
        else:
            self.data_path_edit.setText(f"{current_dir} (默认)")
    
    def _change_data_dir(self):
        """修改数据目录"""
        try:
            current_path = self.storage.get_current_data_dir()
            
            new_dir = QFileDialog.getExistingDirectory(
                self, 
                "选择数据存储目录",
                current_path,
                QFileDialog.Option.ShowDirsOnly
            )
            
            if not new_dir:
                return
            
            new_dir = str(Path(new_dir).resolve())
            
            if new_dir == self.storage.get_current_data_dir():
                QMessageBox.information(self, "提示", "新路径与当前路径相同")
                return
            
            # 检查权限
            try:
                test_file = Path(new_dir) / ".write_test"
                test_file.write_text("test")
                test_file.unlink()
            except Exception as e:
                QMessageBox.warning(self, "错误", f"选择的目录没有写入权限\n{str(e)}")
                return
            
            # 确认修改
            reply = QMessageBox.question(
                self,
                "确认修改",
                f"确定将数据存储位置修改为以下目录吗？\n\n{new_dir}\n\n" +
                "应用将立即开始使用新位置读写数据。",
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
            )
            
            if reply == QMessageBox.StandardButton.No:
                return
            
            # 更新设置
            self.settings.data_directory = new_dir
            
            # 1. 保存设置到新位置
            new_storage = Storage(new_dir)
            new_storage.save_settings(self.settings)
            
            # 2. 关键：更新程序目录的 settings.json，让它指向新位置
            app_dir = get_app_dir()
            app_storage = Storage(app_dir)  # 强制使用程序目录
            app_settings = app_storage.load_settings()
            app_settings.data_directory = new_dir
            app_storage.save_settings(app_settings)
            
            # 3. 更新当前使用的 storage 为新的
            self.storage = new_storage
            
            QMessageBox.information(
                self,
                "修改成功",
                f"数据存储位置已修改为:\n{new_dir}\n\n" +
                "建议重启应用以确保所有功能正常。"
            )
            
            self.data_dir_changed.emit(new_dir)
            self._update_path_display()
            
        except Exception as e:
            QMessageBox.critical(self, "错误", f"修改路径时出错: {str(e)}")
    
    def _reset_to_default(self):
        """恢复默认数据目录"""
        if not self.storage.is_using_custom_dir():
            QMessageBox.information(self, "提示", "当前已经是默认路径")
            return
        
        reply = QMessageBox.question(
            self,
            "确认恢复",
            "确定要恢复默认数据存储位置吗？\n\n" +
            "应用将开始使用程序目录读写数据。",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if reply == QMessageBox.StandardButton.No:
            return
        
        try:
            # 清除 data_directory
            self.settings.data_directory = None
            
            # 保存到程序目录
            app_dir = get_app_dir()
            app_storage = Storage(app_dir)
            app_storage.save_settings(self.settings)
            
            QMessageBox.information(
                self,
                "恢复成功",
                "已恢复默认数据存储位置。\n建议重启应用以确保所有功能正常。"
            )
            
            self.data_dir_changed.emit("")
            self._update_path_display()
            
        except Exception as e:
            QMessageBox.critical(self, "错误", f"恢复默认路径时出错: {str(e)}")
    
    def _on_autostart_changed(self, checked: bool):
        """开机自启选项变化"""
        if checked:
            AutoStartManager.enable(self.start_hidden_check.isChecked())
        else:
            AutoStartManager.disable()
    
    def _save_settings(self):
        """保存设置"""
        try:
            position_map = {
                "屏幕中央": "center",
                "左上角": "top-left",
                "右上角": "top-right"
            }
            self.settings.window_position = position_map.get(self.position_combo.currentText(), "center")
            
            self.settings.start_hidden = self.start_hidden_check.isChecked()
            self.settings.auto_hide = self.autohide_check.isChecked()
            
            # 保存到当前使用的存储位置
            self.storage.save_settings(self.settings)
            
            # 如果当前是自定义位置，同时更新程序目录的指向
            if self.storage.is_using_custom_dir():
                app_dir = get_app_dir()
                app_storage = Storage(app_dir)
                app_settings = app_storage.load_settings()
                app_settings.data_directory = self.storage.get_current_data_dir()
                app_settings.auto_hide = self.settings.auto_hide
                app_settings.start_hidden = self.settings.start_hidden
                app_settings.start_with_system = self.settings.start_with_system
                app_settings.window_position = self.settings.window_position
                app_storage.save_settings(app_settings)
            
            self.settings_changed.emit()
            self.accept()
            
        except Exception as e:
            QMessageBox.critical(self, "保存失败", f"保存设置时出错: {str(e)}")
    
    def _export_data(self):
        """导出数据"""
        try:
            filepath, _ = QFileDialog.getSaveFileName(
                self, "导出数据", "todolist_backup.json",
                "JSON 文件 (*.json)"
            )
            if filepath:
                if self.storage.export_data(filepath):
                    QMessageBox.information(self, "成功", "数据导出成功！")
                else:
                    QMessageBox.warning(self, "错误", "数据导出失败！")
        except Exception as e:
            QMessageBox.critical(self, "错误", f"导出数据时出错: {str(e)}")
    
    def _import_data(self):
        """导入数据"""
        try:
            filepath, _ = QFileDialog.getOpenFileName(
                self, "导入数据", "",
                "JSON 文件 (*.json)"
            )
            if filepath:
                reply = QMessageBox.question(
                    self, "确认", "导入数据将覆盖现有数据，是否继续？",
                    QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
                )
                if reply == QMessageBox.StandardButton.Yes:
                    if self.storage.import_data(filepath):
                        QMessageBox.information(self, "成功", "数据导入成功！请重启应用以生效。")
                    else:
                        QMessageBox.warning(self, "错误", "数据导入失败！")
        except Exception as e:
            QMessageBox.critical(self, "错误", f"导入数据时出错: {str(e)}")
    
    def _clear_all(self):
        """清空所有数据"""
        try:
            reply = QMessageBox.warning(
                self, "警告", "确定要清空所有任务数据吗？此操作不可恢复！",
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
            )
            if reply == QMessageBox.StandardButton.Yes:
                self.storage.save_tasks([])
                QMessageBox.information(self, "成功", "所有数据已清空！")
        except Exception as e:
            QMessageBox.critical(self, "错误", f"清空数据时出错: {str(e)}")
    
    def keyPressEvent(self, event: QKeyEvent):
        """键盘事件"""
        if event.key() == Qt.Key.Key_Escape:
            self.reject()
        else:
            super().keyPressEvent(event)

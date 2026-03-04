#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
数据持久化层 - 支持自定义数据目录
"""

import json
import os
import sys
from typing import List, Optional
from pathlib import Path

from .models import Task, AppSettings


def get_app_dir() -> Path:
    """获取数据存储目录（默认 D:/List_data）"""
    # 使用 D:/List_data 作为默认数据目录
    data_dir = Path("D:/List_data")
    # 确保目录存在
    data_dir.mkdir(parents=True, exist_ok=True)
    return data_dir


class Storage:
    """数据存储管理"""
    
    def __init__(self, custom_data_dir: Optional[str] = None):
        """
        初始化存储路径
        
        Args:
            custom_data_dir: 自定义数据目录，None 则使用程序所在目录
        """
        # 程序所在目录（默认数据位置）
        self.app_dir = get_app_dir()
        
        # 确定数据根目录
        if custom_data_dir:
            root_dir = Path(custom_data_dir)
            self._is_custom = True
        else:
            root_dir = self.app_dir
            self._is_custom = False
        
        # 数据文件路径
        self.data_dir = root_dir / "data"
        self.config_dir = root_dir / "config"
        
        # 确保目录存在
        self.data_dir.mkdir(parents=True, exist_ok=True)
        self.config_dir.mkdir(parents=True, exist_ok=True)
        
        self.tasks_file = self.data_dir / "tasks.json"
        self.settings_file = self.config_dir / "settings.json"
        
        # 调试信息
        print(f"[Storage] App dir: {self.app_dir}")
        print(f"[Storage] Data dir: {self.data_dir}")
        print(f"[Storage] Config file: {self.settings_file}")
        print(f"[Storage] Is custom: {self._is_custom}")
    
    def get_current_data_dir(self) -> str:
        """获取当前数据目录"""
        return str(self.data_dir.parent)
    
    def is_using_custom_dir(self) -> bool:
        """是否使用自定义数据目录"""
        return self._is_custom
    
    def save_tasks(self, tasks: List[Task]):
        """保存任务列表"""
        try:
            self.data_dir.mkdir(parents=True, exist_ok=True)
            data = {"tasks": [task.to_dict() for task in tasks]}
            with open(self.tasks_file, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            print(f"[Storage] Tasks saved to: {self.tasks_file}")
        except Exception as e:
            print(f"[Storage] 保存任务失败: {e}")
            raise
    
    def load_tasks(self) -> List[Task]:
        """加载任务列表"""
        if not self.tasks_file.exists():
            print(f"[Storage] Tasks file not found: {self.tasks_file}")
            return []
        
        try:
            with open(self.tasks_file, "r", encoding="utf-8") as f:
                data = json.load(f)
            tasks = [Task.from_dict(task_data) for task_data in data.get("tasks", [])]
            print(f"[Storage] Loaded {len(tasks)} tasks from: {self.tasks_file}")
            return tasks
        except (json.JSONDecodeError, KeyError, TypeError) as e:
            print(f"[Storage] 加载任务失败: {e}")
            return []
    
    def save_settings(self, settings: AppSettings):
        """保存设置"""
        try:
            self.config_dir.mkdir(parents=True, exist_ok=True)
            with open(self.settings_file, "w", encoding="utf-8") as f:
                json.dump(settings.to_dict(), f, ensure_ascii=False, indent=2)
            print(f"[Storage] Settings saved to: {self.settings_file}")
        except Exception as e:
            print(f"[Storage] 保存设置失败: {e}")
            raise
    
    def load_settings(self) -> AppSettings:
        """加载设置"""
        if not self.settings_file.exists():
            print(f"[Storage] Settings file not found: {self.settings_file}")
            return AppSettings()
        
        try:
            with open(self.settings_file, "r", encoding="utf-8") as f:
                data = json.load(f)
            print(f"[Storage] Settings loaded from: {self.settings_file}")
            return AppSettings.from_dict(data)
        except (json.JSONDecodeError, KeyError, TypeError) as e:
            print(f"[Storage] 加载设置失败: {e}")
            return AppSettings()
    
    def export_data(self, filepath: str) -> bool:
        """导出所有数据"""
        try:
            data = {
                "tasks": [task.to_dict() for task in self.load_tasks()],
                "settings": self.load_settings().to_dict()
            }
            with open(filepath, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            return True
        except Exception as e:
            print(f"[Storage] 导出数据失败: {e}")
            return False
    
    def import_data(self, filepath: str) -> bool:
        """导入数据"""
        try:
            with open(filepath, "r", encoding="utf-8") as f:
                data = json.load(f)
            
            if "tasks" in data:
                tasks = [Task.from_dict(t) for t in data["tasks"]]
                self.save_tasks(tasks)
            
            if "settings" in data:
                settings = AppSettings.from_dict(data["settings"])
                self.save_settings(settings)
            
            return True
        except Exception as e:
            print(f"[Storage] 导入数据失败: {e}")
            return False

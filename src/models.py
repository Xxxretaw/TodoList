#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
数据模型定义
"""

import uuid
from dataclasses import dataclass, field, asdict
from typing import Optional
from enum import Enum


class Quadrant(Enum):
    """四象限枚举"""
    Q1_IMPORTANT_URGENT = "q1"           # 重要且紧急
    Q2_URGENT_NOT_IMPORTANT = "q2"       # 紧急不重要
    Q3_NOT_IMPORTANT_NOT_URGENT = "q3"   # 不重要不紧急
    Q4_COMPLETED = "q4"                  # 已完成


@dataclass
class Task:
    """任务数据模型"""
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    content: str = ""
    is_important: bool = False
    is_urgent: bool = False
    is_completed: bool = False
    quadrant: str = Quadrant.Q3_NOT_IMPORTANT_NOT_URGENT.value
    
    def to_dict(self) -> dict:
        """转换为字典"""
        return asdict(self)
    
    @classmethod
    def from_dict(cls, data: dict) -> "Task":
        """从字典创建"""
        return cls(**data)
    
    def update_quadrant(self):
        """根据重要/紧急状态更新象限"""
        if self.is_completed:
            self.quadrant = Quadrant.Q4_COMPLETED.value
        elif self.is_important and self.is_urgent:
            self.quadrant = Quadrant.Q1_IMPORTANT_URGENT.value
        elif self.is_urgent:
            # 紧急不重要（包含重要不紧急，按用户定义）
            self.quadrant = Quadrant.Q2_URGENT_NOT_IMPORTANT.value
        elif self.is_important:
            # 重要不紧急也归入 Q2
            self.quadrant = Quadrant.Q2_URGENT_NOT_IMPORTANT.value
        else:
            self.quadrant = Quadrant.Q3_NOT_IMPORTANT_NOT_URGENT.value
    
    def complete(self):
        """完成任务"""
        self.is_completed = True
        self.quadrant = Quadrant.Q4_COMPLETED.value
    
    def restore(self):
        """恢复任务（从已完成状态）"""
        self.is_completed = False
        self.update_quadrant()


@dataclass
class AppSettings:
    """应用设置"""
    auto_hide: bool = True
    start_with_system: bool = False
    start_hidden: bool = True
    window_position: str = "center"  # center, top-left, top-right
    data_directory: Optional[str] = None  # 自定义数据目录，None 表示使用默认
    # 主题固定为浅色，不存储在配置中
    
    def to_dict(self) -> dict:
        """转换为字典"""
        return asdict(self)
    
    @classmethod
    def from_dict(cls, data: dict) -> "AppSettings":
        """从字典创建"""
        # 移除旧字段
        data.pop('hotkeys', None)
        data.pop('theme', None)
        return cls(**data)

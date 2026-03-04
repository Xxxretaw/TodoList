#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
TodoList - 轻量级待办事项应用
"""

import sys
import os

# 添加项目目录到路径
project_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, project_dir)

# 高 DPI 支持 - 在创建 QApplication 之前设置
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QApplication

# 启用高 DPI 缩放
QApplication.setHighDpiScaleFactorRoundingPolicy(Qt.HighDpiScaleFactorRoundingPolicy.PassThrough)

from src.app import TodoApp


def main():
    """程序入口"""
    app = TodoApp(sys.argv)
    sys.exit(app.exec())


if __name__ == "__main__":
    main()

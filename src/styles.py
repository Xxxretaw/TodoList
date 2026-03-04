#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Kimi 风格样式定义 (QSS)
"""

# 低饱和度色系
COLORS = {
    # 主色调 - 低饱和莫兰迪色系
    "primary": "#6B7280",        # 灰蓝
    "primary_light": "#9CA3AF",  # 浅灰蓝
    "primary_dark": "#4B5563",   # 深灰蓝
    "accent": "#8B9DC3",         # 灰紫
    
    # 深色主题 - 低饱和度浅色
    "dark_bg": "#F5F5F0",           # 米白/暖灰
    "dark_bg_secondary": "#E8E8E3", # 浅暖灰
    "dark_card": "#FFFFFF",         # 纯白卡片
    "dark_border": "#D4D4CF",       # 淡灰边框
    "dark_text": "#4A4A45",         # 深灰文字
    "dark_text_secondary": "#8A8A85", # 次要文字
    
    # 浅色主题
    "light_bg": "#FFFFFF",
    "light_bg_secondary": "#F8F9FA",
    "light_card": "#FFFFFF",
    "light_border": "#E5E7EB",
    "light_text": "#1F2937",
    "light_text_secondary": "#6B7280",
    
    # 象限颜色 - 低饱和度
    "q1": "#D4A5A5",  # 灰粉 - 重要且紧急
    "q2": "#D4C4A5",  # 米黄 - 紧急不重要
    "q3": "#A5B8D4",  # 灰蓝 - 不重要不紧急
    "q4": "#A5D4B8",  # 灰绿 - 已完成
}


def get_dark_theme() -> str:
    """获取低饱和度浅色主题（作为"暗色"主题使用）"""
    return f"""
    /* 全局样式 - 优化字体渲染 */
    QWidget {{
        font-family: "Microsoft YaHei", "PingFang SC", "Noto Sans CJK SC", "Source Han Sans SC", sans-serif;
        font-size: 14px;
        color: {COLORS["dark_text"]};
    }}
    
    /* 主窗口 - 米白色背景 */
    QMainWindow, QWidget#MainWindow {{
        background-color: {COLORS["dark_bg"]};
        border: none;
    }}
    
    /* 卡片容器 - 白色卡片带阴影效果 */
    QWidget#Card {{
        background-color: {COLORS["dark_card"]};
        border-radius: 12px;
        border: 1px solid {COLORS["dark_border"]};
    }}
    
    /* 输入框 - 平衡留白和文字显示 */
    QLineEdit, QTextEdit {{
        background-color: {COLORS["dark_bg_secondary"]};
        border: 1px solid {COLORS["dark_border"]};
        border-radius: 6px;
        padding: 0.4em 0.8em;
        min-height: 2em;
        color: {COLORS["dark_text"]};
        font-size: 13px;
    }}
    
    QLineEdit:focus, QTextEdit:focus {{
        border-color: #A0A0A0;
        background-color: {COLORS["dark_card"]};
    }}
    
    QLineEdit::placeholder, QTextEdit::placeholder {{
        color: {COLORS["dark_text_secondary"]};
    }}
    
    /* 按钮 - 灰色系，无紫色 */
    QPushButton {{
        background-color: #F5F5F0;
        border: 1px solid #D4D4CF;
        border-radius: 6px;
        padding: 0.5em 1em;
        color: #4A4A45;
        font-weight: 500;
        font-size: 14px;
    }}
    
    QPushButton:hover {{
        background-color: #E8E8E3;
        border-color: #B8B8B3;
    }}
    
    QPushButton:pressed {{
        background-color: #DCDCD7;
        border-color: #A8A8A3;
    }}
    
    QPushButton:disabled {{
        background-color: #F0F0EB;
        color: #A0A0A0;
        border-color: #E0E0DB;
    }}
    
    /* Emoji 按钮 - 灰色系 */
    QPushButton#EmojiButton {{
        background-color: #FAFAF8;
        border: 1px solid #D4D4CF;
        border-radius: 6px;
        padding: 4px;
        min-width: 1.8em;
        min-height: 1.8em;
        font-family: 'Segoe UI Emoji', 'Apple Color Emoji', 'NotoColorEmoji', 'Noto Color Emoji', sans-serif;
        font-size: 16px;
        line-height: 1.2;
        color: #4A4A45;
    }}
    
    QPushButton#EmojiButton:hover {{
        background-color: #F0F0EC;
        border-color: #B8B8B3;
    }}
    
    /* 次要按钮 - 灰色系 */
    QPushButton#SecondaryButton {{
        background-color: #FAFAF8;
        border: 1px solid #D4D4CF;
        color: #4A4A45;
        font-size: 14px;
    }}
    
    QPushButton#SecondaryButton:hover {{
        background-color: #F0F0EC;
        border-color: #B8B8B3;
    }}
    
    /* 下拉选框 - 与整体灰色风格统一 */
    QComboBox {{
        background-color: #FAFAF8;
        border: 1px solid #D4D4CF;
        border-radius: 6px;
        padding: 0.4em 2em 0.4em 0.8em;
        min-height: 2em;
        color: #4A4A45;
        font-size: 13px;
    }}
    
    QComboBox:hover {{
        background-color: #F5F5F0;
        border-color: #B8B8B3;
    }}
    
    QComboBox:focus {{
        border-color: #A0A0A0;
    }}
    
    QComboBox::drop-down {{
        subcontrol-origin: padding;
        subcontrol-position: center right;
        width: 24px;
        border-left: none;
    }}
    
    QComboBox::down-arrow {{
        image: none;
        width: 16px;
        height: 16px;
    }}
    
    QComboBox QAbstractItemView {{
        background-color: #FAFAF8;
        border: 1px solid #D4D4CF;
        border-radius: 6px;
        selection-background-color: #E8E8E3;
        selection-color: #4A4A45;
    }}
    
    /* 复选框 */
    QCheckBox {{
        spacing: 8px;
        color: {COLORS["dark_text"]};
    }}
    
    QCheckBox::indicator {{
        width: 18px;
        height: 18px;
        border: 2px solid {COLORS["dark_border"]};
        border-radius: 4px;
        background-color: {COLORS["dark_card"]};
    }}
    
    QCheckBox::indicator:checked {{
        background-color: #808080;
        border-color: #A0A0A0;
    }}
    
    QCheckBox::indicator:hover {{
        border-color: #A0A0A0;
    }}
    
    /* 滚动条 */
    QScrollBar:vertical {{
        background-color: {COLORS["dark_bg_secondary"]};
        width: 8px;
        border-radius: 4px;
    }}
    
    QScrollBar::handle:vertical {{
        background-color: {COLORS["dark_border"]};
        border-radius: 4px;
        min-height: 30px;
    }}
    
    QScrollBar::handle:vertical:hover {{
        background-color: #808080;
    }}
    
    /* 任务项样式 - 浅灰背景 */
    QWidget#TaskItem {{
        background-color: {COLORS["dark_bg_secondary"]};
        border-radius: 8px;
        border: 1px solid transparent;
    }}
    
    QWidget#TaskItem:hover {{
        border-color: {COLORS["dark_border"]};
        background-color: {COLORS["dark_card"]};
    }}
    
    /* 象限标题 - 低饱和度颜色 */
    QLabel#QuadrantTitle {{
        font-size: 16px;
        font-weight: 600;
        padding: 5px 0;
    }}
    
    QLabel#QuadrantTitle_q1 {{ color: #B89090; }}  /* 灰粉 */
    QLabel#QuadrantTitle_q2 {{ color: #B8A890; }}  /* 米黄 */
    QLabel#QuadrantTitle_q3 {{ color: #90A0B8; }}  /* 灰蓝 */
    QLabel#QuadrantTitle_q4 {{ color: #90B8A0; }}  /* 灰绿 */
    
    /* 关闭按钮 */
    QPushButton#CloseButton {{
        background-color: transparent;
        border: none;
        border-radius: 18px;
        font-size: 20px;
        color: {COLORS["dark_text_secondary"]};
    }}
    
    QPushButton#CloseButton:hover {{
        background-color: #E8E8E3;
        color: {COLORS["dark_text"]};
    }}
    
    /* 标签 */
    QLabel {{
        color: {COLORS["dark_text"]};
        background: transparent;
    }}
    
    QLabel#SecondaryText {{
        color: {COLORS["dark_text_secondary"]};
        font-size: 12px;
    }}
    
    /* 菜单 */
    QMenu {{
        background-color: {COLORS["dark_card"]};
        border: 1px solid {COLORS["dark_border"]};
        border-radius: 8px;
        padding: 5px;
    }}
    
    QMenu::item {{
        padding: 8px 25px;
        border-radius: 4px;
    }}
    
    QMenu::item:selected {{
        background-color: #808080;
        color: white;
    }}
    
    /* 对话框 */
    QDialog {{
        background-color: {COLORS["dark_bg"]};
    }}
    
    /* 分组框 */
    QGroupBox {{
        border: 1px solid {COLORS["dark_border"]};
        border-radius: 8px;
        margin-top: 10px;
        padding-top: 15px;
        font-weight: 500;
    }}
    
    QGroupBox::title {{
        subcontrol-origin: margin;
        left: 10px;
        padding: 0 5px;
        color: #808080;
    }}
    """


def get_light_theme() -> str:
    """获取浅色主题样式"""
    return f"""
    /* 全局样式 - 优化字体渲染 */
    QWidget {{
        font-family: "Microsoft YaHei", "PingFang SC", "Noto Sans CJK SC", "Source Han Sans SC", sans-serif;
        font-size: 14px;
        color: {COLORS["light_text"]};
    }}
    
    /* 主窗口 */
    QMainWindow, QWidget#MainWindow {{
        background-color: {COLORS["light_bg"]};
        border: none;
    }}
    
    /* 卡片容器 */
    QWidget#Card {{
        background-color: {COLORS["light_card"]};
        border-radius: 12px;
        border: 1px solid {COLORS["light_border"]};
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
    }}
    
    /* 输入框 - 平衡留白和文字显示 */
    QLineEdit, QTextEdit {{
        background-color: {COLORS["light_bg_secondary"]};
        border: 1px solid {COLORS["light_border"]};
        border-radius: 6px;
        padding: 0.4em 0.8em;
        min-height: 2em;
        color: {COLORS["light_text"]};
        font-size: 13px;
    }}
    
    QLineEdit:focus, QTextEdit:focus {{
        border-color: #A0A0A0;
        background-color: white;
    }}
    
    QLineEdit::placeholder, QTextEdit::placeholder {{
        color: {COLORS["light_text_secondary"]};
    }}
    
    /* 按钮 - 灰色系，无紫色 */
    QPushButton {{
        background-color: #F5F5F5;
        border: 1px solid #D0D0D0;
        border-radius: 6px;
        padding: 8px 16px;
        color: #4A4A4A;
        font-weight: 500;
        font-size: 14px;
    }}
    
    QPushButton:hover {{
        background-color: #E8E8E8;
        border-color: #B8B8B8;
    }}
    
    QPushButton:pressed {{
        background-color: #DCDCDC;
        border-color: #A8A8A8;
    }}
    
    /* 次要按钮 */
    QPushButton#SecondaryButton {{
        background-color: white;
        border: 1px solid #D0D0D0;
        color: #4A4A4A;
        font-size: 14px;
    }}
    
    QPushButton#SecondaryButton:hover {{
        background-color: #F5F5F5;
        border-color: #B8B8B8;
    }}
    
    /* Emoji 按钮 - 灰色系 */
    QPushButton#EmojiButton {{
        background-color: #FAFAFA;
        border: 1px solid #D0D0D0;
        border-radius: 6px;
        padding: 4px;
        min-width: 1.8em;
        min-height: 1.8em;
        font-family: 'Segoe UI Emoji', 'Apple Color Emoji', 'NotoColorEmoji', 'Noto Color Emoji', sans-serif;
        font-size: 16px;
        line-height: 1.2;
        color: #4A4A4A;
    }}
    
    QPushButton#EmojiButton:hover {{
        background-color: #F0F0F0;
        border-color: #B8B8B8;
    }}
    
    /* 下拉选框 - 与整体灰色风格统一 */
    QComboBox {{
        background-color: white;
        border: 1px solid #D0D0D0;
        border-radius: 6px;
        padding: 0.4em 2em 0.4em 0.8em;
        min-height: 2em;
        color: #4A4A4A;
        font-size: 13px;
    }}
    
    QComboBox:hover {{
        background-color: #F8F8F8;
        border-color: #B8B8B8;
    }}
    
    QComboBox:focus {{
        border-color: #A0A0A0;
    }}
    
    QComboBox::drop-down {{
        subcontrol-origin: padding;
        subcontrol-position: center right;
        width: 24px;
        border-left: none;
    }}
    
    QComboBox::down-arrow {{
        image: none;
        width: 16px;
        height: 16px;
    }}
    
    QComboBox QAbstractItemView {{
        background-color: white;
        border: 1px solid #D0D0D0;
        border-radius: 6px;
        selection-background-color: #F0F0F0;
        selection-color: #4A4A4A;
    }}
    
    /* 复选框 */
    QCheckBox {{
        spacing: 8px;
        color: {COLORS["light_text"]};
    }}
    
    QCheckBox::indicator {{
        width: 18px;
        height: 18px;
        border: 2px solid {COLORS["light_border"]};
        border-radius: 4px;
        background-color: white;
    }}
    
    QCheckBox::indicator:checked {{
        background-color: #808080;
        border-color: #A0A0A0;
    }}
    
    QCheckBox::indicator:hover {{
        border-color: #A0A0A0;
    }}
    
    /* 滚动条 */
    QScrollBar:vertical {{
        background-color: {COLORS["light_bg_secondary"]};
        width: 8px;
        border-radius: 4px;
    }}
    
    QScrollBar::handle:vertical {{
        background-color: #D1D5DB;
        border-radius: 4px;
        min-height: 30px;
    }}
    
    QScrollBar::handle:vertical:hover {{
        background-color: #808080;
    }}
    
    /* 任务项样式 */
    QWidget#TaskItem {{
        background-color: {COLORS["light_bg_secondary"]};
        border-radius: 8px;
        border: 1px solid transparent;
    }}
    
    QWidget#TaskItem:hover {{
        border-color: {COLORS["light_border"]};
        background-color: white;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
    }}
    
    /* 象限标题 */
    QLabel#QuadrantTitle {{
        font-size: 16px;
        font-weight: 600;
        padding: 5px 0;
    }}
    
    QLabel#QuadrantTitle_q1 {{ color: {COLORS["q1"]}; }}
    QLabel#QuadrantTitle_q2 {{ color: {COLORS["q2"]}; }}
    QLabel#QuadrantTitle_q3 {{ color: {COLORS["q3"]}; }}
    QLabel#QuadrantTitle_q4 {{ color: {COLORS["q4"]}; }}
    
    /* 关闭按钮 */
    QPushButton#CloseButton {{
        background-color: transparent;
        border: none;
        border-radius: 18px;
        font-size: 20px;
        color: {COLORS["light_text_secondary"]};
    }}
    
    QPushButton#CloseButton:hover {{
        background-color: {COLORS["light_bg_secondary"]};
        color: {COLORS["light_text"]};
    }}
    
    /* 标签 */
    QLabel {{
        color: {COLORS["light_text"]};
        background: transparent;
    }}
    
    QLabel#SecondaryText {{
        color: {COLORS["light_text_secondary"]};
        font-size: 12px;
    }}
    
    /* 菜单 */
    QMenu {{
        background-color: white;
        border: 1px solid {COLORS["light_border"]};
        border-radius: 8px;
        padding: 5px;
    }}
    
    QMenu::item {{
        padding: 8px 25px;
        border-radius: 4px;
    }}
    
    QMenu::item:selected {{
        background-color: #808080;
        color: white;
    }}
    
    /* 对话框 */
    QDialog {{
        background-color: {COLORS["light_bg"]};
    }}
    """


def get_theme(theme_name: str) -> str:
    """获取指定主题的样式"""
    if theme_name == "dark":
        return get_dark_theme()
    else:
        return get_light_theme()

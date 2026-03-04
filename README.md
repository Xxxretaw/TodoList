# TodoList - 轻量级待办事项应用

一个基于 PyQt6 开发的桌面待办事项应用，采用四象限管理法（艾森豪威尔矩阵）帮助用户高效管理任务。

## 功能特性

- **双模式切换**
  - 快速记录模式 - 极简输入，不打断工作流
  - 四象限模式 - 可视化任务管理看板

- **全局快捷键**
  - `Alt+T` - 快速唤出快速记录模式
  - `Alt+Shift+T` - 直接打开四象限模式
  - `Esc` - 隐藏窗口

- **智能分类**
  - 根据重要/紧急程度自动归类到四个象限
  - 支持拖拽调整任务优先级
  - 已完成任务自动归档

- **系统托盘**
  - 后台常驻，一键唤出
  - 失焦自动隐藏
  - 支持开机自启

- **数据管理**
  - 默认存储于 `D:\List_data\`
  - 支持自定义数据存储路径
  - 数据导出/导入备份

- **界面设计**
  - 灰绿色护眼配色（#6B8E7B → #8FBC8F）
  - 毛玻璃效果卡片
  - 深色/浅色自适应

## 四象限管理法

| 象限 | 名称 | 策略 | 示例 |
|------|------|------|------|
| Q1 | 重要且紧急 | 立即执行 | 项目截止、紧急会议 |
| Q2 | 重要不紧急 | 计划安排 | 学习提升、健康管理 |
| Q3 | 紧急不重要 | 委托他人 | 日常邮件、临时电话 |
| Q4 | 不重要不紧急 | 尽量不做 | 娱乐消遣、无效社交 |

## 快捷键说明

| 快捷键 | 功能描述 |
|--------|----------|
| `Alt + T` | 唤出快速记录模式（置顶输入框，添加新任务） |
| `Alt + Shift + T` | 打开四象限模式（查看管理所有任务） |
| `Esc` | 隐藏窗口到系统托盘 |

## 安装与使用

### 方法一：便携版（推荐）

1. 下载 `TodoList.exe`
2. 双击直接运行，无需安装
3. 数据自动保存至 `D:\List_data\`（自动创建）

### 方法二：安装版

运行 `install.bat`：
```batch
install.bat
```

安装内容：
- 复制程序到 `%LOCALAPPDATA%\TodoList`
- 创建桌面快捷方式
- 创建开始菜单快捷方式

卸载：
- 便携版：直接删除文件
- 安装版：运行 `uninstall.bat` 或删除 `%LOCALAPPDATA%\TodoList`

### 方法三：制作安装包

1. 安装 [NSIS](https://nsis.sourceforge.io/)
2. 打开 `TodoList_Installer.nsi`
3. 点击"编译脚本"
4. 生成 `TodoList_安装程序.exe`

## 项目结构

```
todolist/
├── main.py                    # 程序入口
├── TodoList.exe              # 打包后的可执行文件
├── TodoList_Installer.nsi    # NSIS 安装脚本
├── install.bat               # 安装脚本
├── uninstall.bat             # 卸载脚本
├── README.md                 # 项目说明
├── DESIGN.md                 # 设计文档
├── .gitignore                # Git 忽略配置
├── assets/                   # 资源文件
│   ├── icon.png              # 应用图标
│   ├── icon.svg              # 矢量图标
│   ├── icon_matrix.png       # 四象限备选图标
│   └── app_icon.ico          # Windows 图标
├── src/                      # 源代码
│   ├── __init__.py
│   ├── app.py                # 主应用类（窗口管理、生命周期）
│   ├── quick_mode.py         # 快速记录模式 UI
│   ├── matrix_mode.py        # 四象限模式 UI
│   ├── settings_dialog.py    # 设置对话框
│   ├── storage.py            # 数据持久化（JSON 存储）
│   ├── models.py             # 数据模型（Task, AppSettings）
│   ├── hotkey_manager.py     # 全局热键管理
│   ├── tray_icon.py          # 系统托盘图标
│   ├── autostart.py          # 开机自启管理
│   └── styles.py             # QSS 样式定义
├── config/                   # 配置文件
│   └── settings.json         # 应用设置
└── data/                     # 任务数据
    └── tasks.json            # 任务列表
```

## 数据存储

### 默认位置
- **Windows**: `D:\List_data\`

### 文件说明
| 文件 | 说明 |
|------|------|
| `config/settings.json` | 应用设置（主题、热键、数据路径等） |
| `data/tasks.json` | 任务数据（标题、优先级、完成状态等） |

### 修改数据路径
1. 打开应用，进入四象限模式
2. 点击右上角 ⚙️ 设置按钮
3. 在"数据存储"区域点击"修改位置..."
4. 选择新的存储目录
5. 应用立即开始使用新位置

**注意**：修改路径不会自动迁移旧数据，如需保留请使用"导出数据"功能备份。

## 开发构建

### 环境要求
- Python 3.9+
- Windows 10/11

### 安装依赖
```bash
pip install PyQt6 pillow pyinstaller
pip install keyboard  # 全局热键支持
```

### 运行源码
```bash
python main.py
```

### 打包为 exe
```bash
python -m PyInstaller ^
  --name=TodoList ^
  --windowed ^
  --onefile ^
  --icon=assets/app_icon.ico ^
  --add-data="src;src" ^
  --add-data="assets;assets" ^
  --clean ^
  main.py
```

## 技术栈

| 模块 | 技术 | 说明 |
|------|------|------|
| GUI 框架 | PyQt6 | 跨平台桌面应用框架 |
| 热键监听 | keyboard | 全局快捷键支持 |
| 数据存储 | JSON | 轻量级本地存储 |
| 打包工具 | PyInstaller | 打包为独立 exe |
| 图标生成 | Pillow | 程序化生成图标 |

## 核心代码说明

### 热键管理（src/hotkey_manager.py）
```python
# 注册全局热键
keyboard.add_hotkey('alt+t', self._on_quick_mode)
keyboard.add_hotkey('alt+shift+t', self._on_matrix_mode)
```

### 四象限计算（src/models.py）
```python
def update_quadrant(self):
    if self.is_completed:
        self.quadrant = "q4"  # 已完成
    elif self.is_important and self.is_urgent:
        self.quadrant = "q1"  # 重要且紧急
    elif self.is_urgent or self.is_important:
        self.quadrant = "q2"  # 重要/紧急其一
    else:
        self.quadrant = "q3"  # 不重要不紧急
```

### 数据存储（src/storage.py）
```python
# 默认数据路径：D:/List_data
def get_app_dir() -> Path:
    data_dir = Path("D:/List_data")
    data_dir.mkdir(parents=True, exist_ok=True)
    return data_dir
```

## License

MIT License

---

**提示**: 首次运行时应用会自动创建 `D:\List_data\` 目录用于存储数据。

# Student Management System (OOP Python)

一个基于面向对象编程思想的Python学生管理系统，采用命令行交互界面，支持学生信息的增删改查及数据持久化存储。

## 项目概述

本项目是一个轻量级的学生信息管理系统，运用Python面向对象编程范式设计实现。系统提供了完整的学生信息管理功能，包括添加、删除、修改、查询学生信息，以及数据的本地持久化存储。项目结构清晰，代码简洁，适合Python初学者学习OOP编程思想。

## 核心功能

| 功能 | 描述 |
|------|------|
| 添加学生 | 录入学生姓名、年龄、学号、性别、手机号、描述等信息 |
| 删除学生 | 根据姓名和学号删除指定学生记录 |
| 修改学生 | 更新已存在学生的各项信息 |
| 单个查询 | 按姓名和学号精确查询单个学生信息 |
| 全部查询 | 查看系统中所有学生信息（需管理员密码验证） |
| 数据保存 | 将学生数据持久化存储到本地文件 |
| 自动加载 | 系统启动时自动加载已保存的学生数据 |

## 技术架构

### 技术栈

- **Python 3.12+** - 核心开发语言
- **python-dotenv** - 环境变量管理

### 项目结构

```
Student_Management_System_OOP_Python/
├── main.py          # 程序入口文件
├── student.py       # Student学生实体类
├── StudentCMS.py    # StudentCMS管理系统核心类
├── stu.txt          # 学生数据存储文件
├── .env             # 环境变量配置文件
└── README.md        # 项目说明文档
```

## 安装指南

### 环境要求

- Python 3.12 或更高版本
- pip 包管理器

### 安装步骤

1. **克隆项目**

```bash
git clone https://github.com/your-username/Student_Management_System_OOP_Python.git
cd Student_Management_System_OOP_Python
```

2. **安装依赖**

```bash
pip install python-dotenv
```

3. **配置环境变量**

创建 `.env` 文件并设置管理员密码：

```env
manager_password='your_password_here'
```

## 使用说明

### 启动系统

```bash
python main.py
```

### 操作菜单

系统启动后将显示以下功能菜单：

```
******************************
学生管理系统
    1.添加学生信息
    2.删除学生信息
    3.修改学生信息
    4.查询单个学生信息
    5.查询所有学生信息
    6.保存学生信息
    0.退出系统
******************************
```

### 功能演示

**添加学生信息：**
```
请输入您的选择：1
请输入学生姓名：张三
请输入学生年龄：20
请输入学生学号：2024001
请输入学生性别：男
请输入学生手机号：13800138000
请输入学生描述：计算机科学专业
添加成功
```

**查询学生信息：**
```
请输入您的选择：4
请输入需要查询的学生姓名：张三
请输入需要查询的学生学号：2024001
查询到的学生信息：
姓名：张三，年龄：20，学号：2024001，性别：男，手机号：13800138000，描述：计算机科学专业
```

## 类结构说明

### Student 类

学生实体类，用于封装学生基本信息。

**文件位置：** [student.py](student.py)

**属性：**

| 属性名 | 类型 | 描述 |
|--------|------|------|
| name | str | 学生姓名 |
| age | int | 学生年龄 |
| id | str | 学生学号 |
| gender | str | 学生性别 |
| phone | str | 联系电话 |
| desc | str | 备注描述 |

**方法：**

| 方法 | 描述 |
|------|------|
| `__init__(name, age, id, gender, phone, desc)` | 构造函数，初始化学生对象 |
| `__str__()` | 返回学生信息的格式化字符串 |

### StudentCMS 类

学生管理系统核心类，实现所有业务逻辑。

**文件位置：** [StudentCMS.py](StudentCMS.py)

**属性：**

| 属性名 | 类型 | 描述 |
|--------|------|------|
| stu_list | list[Student] | 学生对象列表 |

**方法：**

| 方法 | 描述 |
|------|------|
| `show_view()` | 显示系统功能菜单 |
| `add_stu()` | 添加学生信息 |
| `del_stu()` | 删除学生信息 |
| `update_stu()` | 修改学生信息 |
| `qury_stu()` | 查询单个学生信息 |
| `showall_stu()` | 显示所有学生信息（需密码验证） |
| `save_stu()` | 保存学生数据到文件 |
| `load_stu()` | 从文件加载学生数据 |
| `execute()` | 系统主循环执行入口 |

## 主要功能模块介绍

### 数据持久化模块

系统采用文件存储方式实现数据持久化：

- **存储格式：** 将学生对象列表转换为字典列表，以字符串形式写入文本文件
- **加载机制：** 系统启动时自动读取数据文件，使用 `eval()` 解析并重建学生对象
- **自动保存：** 退出系统时自动保存当前数据

**核心代码：**

```python
def save_stu(self):
    with open('./Student_Management_System_OOP_Python/stu.txt','w',encoding='utf-8') as f:
        stu_dict = [stu.__dict__ for stu in self.stu_list]
        f.write(str(stu_dict))

def load_stu(self):
    with open('./Student_Management_System_OOP_Python/stu.txt','r',encoding='utf-8') as f:
        stu_data = f.read()
        stu_list = eval(stu_data)
        self.stu_list = [Student(**stu) for stu in stu_list]
```

### 安全验证模块

查询所有学生信息功能采用密码保护机制：

- 使用 `python-dotenv` 从 `.env` 文件读取管理员密码
- 敏感信息与代码分离，符合安全最佳实践

### 用户交互模块

- 命令行交互界面，操作简单直观
- 输入验证与错误提示
- 操作确认机制（如删除、退出前确认）

## 面向对象设计思想

本项目充分体现了OOP的核心思想：

1. **封装**
   - `Student` 类封装学生数据和相关操作
   - `StudentCMS` 类封装系统业务逻辑

2. **单一职责原则**
   - `student.py` 专注于学生实体定义
   - `StudentCMS.py` 专注于管理系统逻辑
   - `main.py` 专注于程序入口

3. **模块化设计**
   - 各模块职责清晰，耦合度低
   - 便于维护和扩展

## 贡献指南

欢迎对本项目提出建议和改进！

### 贡献方式

1. Fork 本仓库
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 提交 Pull Request

### 代码规范

- 遵循 PEP 8 Python 代码风格指南
- 添加必要的文档字符串
- 保持代码简洁清晰

## 未来计划

- [ ] 支持数据库存储
- [ ] 添加学生成绩管理功能
- [ ] 实现图形用户界面 (GUI)
- [ ] 添加数据导出功能
- [ ] 支持批量导入学生数据

## 许可证

本项目采用 MIT 许可证。详见 [LICENSE](LICENSE) 文件。

---

**作者：** Your Name

**最后更新：** 2024

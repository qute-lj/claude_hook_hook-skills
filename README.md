# Claude Hook 技能项目

🚀 **智能上下文注入系统** - 为 Claude Code 配置自动化技能调用和工作流支持

## 📋 项目概述

本项目实现了一套完整的 Claude Hook 机制，能够在用户提交提示词时自动检测关键词并注入相应的技能上下文，大幅提升开发效率和代码质量。

## 🎯 核心功能

### 智能技能注入
- **Python 技能**: 检测 "py" + "skill" 关键词，自动调用 Python 编程标准
- **Julia REPL 技能**: 检测 REPL 或 Julia 服务器相关关键词，自动调用 Julia REPL Server
- **多语言支持**: 支持编程语言的智能识别和技能调用
- **无缝集成**: 与 Claude Code 完美集成，用户体验流畅

### 规范化工作流
- **完整模板集**: 提供需求分析、设计文档、任务管理等标准化模板
- **最佳实践**: 遵循 SOLID、KISS、DRY、YAGNI 等软件工程原则
- **模块化设计**: 支持组件化开发和代码复用

## 📁 项目结构

```
hook-skills/
├── inject_context_python-coding-standard.py  # Python 编码标准 Hook - 指令注入
├── inject_py_skill.py                  # Python 完整版 Hook - 文件内容注入
├── inject_context_julia-repl-server.py # Julia REPL Server Hook
├── check_hook.py                        # Hook 测试脚本
├── README.md                            # 项目文档
└── .spec-workflow/                      # 工作流模板目录
    └── templates/               # 标准化模板集
        ├── requirements-template.md    # 需求文档模板
        ├── design-template.md          # 设计文档模板
        ├── tasks-template.md           # 任务管理模板
        ├── product-template.md         # 产品愿景模板
        ├── tech-template.md            # 技术标准模板
        └── structure-template.md       # 项目结构模板
```

## 🔧 安装与配置

### 1. Hook 配置

#### Python 技能 Hook
将以下命令绑定到 Claude Code 的 `UserPromptSubmit` Hook 事件：

```bash
python -u ./inject_context_python-coding-standard.py
```

#### Julia REPL Server Hook
同时可以添加另一个 Hook 来支持 Julia 语言：

```bash
python -u ./inject_context_julia-repl-server.py
```

### 2. 技能文件配置

确保 Python 编码标准技能文件位于：
```
C:\Users\DELL\.claude\skills\python-coding-standard\SKILL.md
```

### 3. 权限设置

确保 Python 解释器有权限访问 Hook 脚本和技能文件。

## 🚀 使用方法

### 自动技能触发

当用户输入包含以下关键词组合时，Hook 自动触发：

| 关键词组合 | 触发效果 | 注入内容 |
|-----------|----------|----------|
| `py` + `skill` | Python 编程标准 | `调用python-coding-standard skill` |
| 包含 `repl` | Julia REPL Server | `调用julia-repl-server skill` |
| (`julia` 或 `jl`) + `repl` | Julia REPL Server | `调用julia-repl-server skill` |
| (`julia` 或 `jl`) + `server` | Julia REPL Server | `调用julia-repl-server skill` |

**Python 技能示例输入：**
```
帮我用 py 技能优化这段代码
```

**Julia REPL 技能示例输入：**
```
启动 julia repl 环境
使用 jl server 执行计算
打开 repl 进行交互
```

**系统响应：**
```
[System Instruction]: 调用julia-repl-server skill
```

### 手动测试 Hook

```bash
# 测试 Hook 配置是否正确
python check_hook.py
```

## 📚 Hook 脚本详解

### inject_context_python-coding-standard.py (Python 编码标准 Hook)

**功能**: 关键词检测 + 指令注入
- 检测用户输入中的 "py" 和 "skill" 关键词
- 命中时注入技能调用指令
- 适用于轻量级技能触发场景

**工作流程:**
1. 读取 `sys.stdin` 的 JSON 输入
2. 提取 `prompt` 字段并转换为小写
3. 关键词匹配：`"py" in prompt and "skill" in prompt`
4. 构造 Hook 输出格式

### inject_py_skill.py (完整版)

**功能**: 关键词检测 + 文件内容注入
- 检测关键词组合
- 直接读取并注入完整的技能文件内容
- 适用于需要完整技能文档的场景

**关键配置:**
```python
BASE_DIR = r"C:\Users\DELL\.claude\skills\python-coding-standard"
TARGET_FILENAME = "SKILL.md"
```

### inject_context_julia-repl-server.py (Julia REPL Hook)

**功能**: Julia REPL Server 技能检测与指令注入
- 检测多种 Julia 相关关键词组合
- 支持灵活的触发条件：单独 `repl` 或 `julia/jl` + `repl/server`
- 命中时注入 Julia REPL Server 技能调用指令

**触发条件:**
1. 包含 `repl` 则触发
2. 包含 (`jl` 或 `julia`) and `repl` 则触发
3. 包含 (`jl` 或 `julia`) and `server`则触发

**关键词检测逻辑:**
```python
jl_keywords = ["jl", "julia"]
repl_keywords = ["repl"]
server_keywords = ["server"]
condition_met = repl_found or (jl_found and server_found)
```

### check_hook.py (测试脚本)

**功能**: Hook 配置验证
- 输出明显的成功提示信息
- 使用 `sys.exit(2)` 测试消息拦截机制
- 用于验证 Hook 系统是否正常工作

## 🔍 Hook 数据格式

### 输入格式 (stdin)

```json
{
    "prompt": "用户输入的提示词内容"
}
```

### 输出格式 (stdout)

```json
{
    "hookSpecificOutput": {
        "hookEventName": "UserPromptSubmit",
        "additionalContext": "\n\n[System Instruction]: 调用python-coding-standard skill"
    }
}
```

## 📖 工作流模板

本 项目提供了完整的软件开发文档模板：

### 需求文档 (requirements-template.md)
- 用户故事格式
- 验收标准定义
- 非功能性需求规范

### 设计文档 (design-template.md)
- 架构设计原则
- 组件接口定义
- 数据模型规范
- 错误处理策略
- 测试策略制定

### 其他模板
- **任务管理**: 任务拆解和进度跟踪
- **产品愿景**: 产品目标和价值定位
- **技术标准**: 编码规范和最佳实践
- **项目结构**: 代码组织原则

## 🛠️ 开发指南

### 添加新技能 Hook

1. **复制现有脚本**:
   ```bash
   cp inject_context_python-coding-standard.py inject_new_skill_context.py
   ```

2. **修改关键词检测**:
   ```python
   # 将关键词改为新技能的触发词
   if "新关键词1" in prompt and "新关键词2" in prompt:
       extra_msg = "调用new-skill"
   ```

3. **更新 Hook 配置**:
   在 Claude Code 中配置新的 Hook 命令

### 自定义技能文件路径

在 `inject_py_skill.py` 中修改配置：
```python
BASE_DIR = r"C:\你的\自定义\路径"
TARGET_FILENAME = "YOUR_SKILL.md"
```

## 🔧 故障排除

### 常见问题

**1. Hook 未触发**
- 检查 Python 路径是否正确
- 验证脚本文件权限
- 确认 Hook 配置绑定到正确事件

**2. 技能文件未找到**
```python
# 检查文件是否存在
import os
if os.path.exists(target_file_path):
    print("文件存在")
else:
    print("文件不存在:", target_file_path)
```

**3. 编码问题**
- 确保技能文件使用 UTF-8 编码
- 检查 Python 脚本的编码声明

### 调试技巧

**启用详细日志**:
所有脚本都包含详细的调试信息，输出到 `stderr`：

```python
print(">>> [DEBUG] 调试信息", file=sys.stderr)
```

**手动测试**:
```bash
echo '{"prompt": "py skill test"}' | python inject_context_python-coding-standard.py
```

## 🤝 贡献指南

1. **Fork** 本仓库
2. **创建特性分支**: `git checkout -b feature/new-skill`
3. **提交更改**: `git commit -am 'Add new skill hook'`
4. **推送分支**: `git push origin feature/new-skill`
5. **提交 Pull Request**

## 📄 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情

## 🙏 致谢

感谢 Claude Code 提供强大的 Hook 机制，让自动化技能调用成为可能。

---

**📞 联系方式**: 如有问题或建议，请通过 Issue 或 Pull Request 与我们联系。

**⭐ 如果这个项目对你有帮助，请给我们一个 Star！**
# Multi-Agent Dialogue System

[![CI](https://github.com/aimasteracc/multi-agent-dialogue/actions/workflows/ci.yml/badge.svg)](https://github.com/aimasteracc/multi-agent-dialogue/actions/workflows/ci.yml)
[![codecov](https://codecov.io/gh/aimasteracc/multi-agent-dialogue/branch/main/graph/badge.svg)](https://codecov.io/gh/aimasteracc/multi-agent-dialogue)
[![Python Version](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)

[English](README.en.md) | [日本語](README.ja.md) | 中文

一个基于 MCP（Model Context Protocol）的多智能体对话系统，允许不同 IDE 中的 AI 助手进行结构化对话。

## ✨ 特性

- 🤖 **多智能体支持**：支持 Roo Code、Copilot、Cursor、Kiro、Cline 等多种 AI 助手
- 🔄 **智能轮次管理**：支持轮询、随机和优先级等多种发言策略
- ⚡ **智能打断机制**：AI 自动判断打断时机，无需人工干预
- 🌐 **跨 IDE 协作**：支持 VS Code、Cursor、Kiro 等多种 IDE
- 📝 **多场景应用**：技术讨论、协作编程、代码审查、内容创作等
- 🔒 **类型安全**：使用 mypy strict 模式，确保类型安全
- ✅ **高质量代码**：遵循 SOLID 原则，使用 TDD 开发方法
- 📊 **属性测试**：使用 Hypothesis 进行属性测试，确保正确性

## 🚀 快速开始

### 安装

```bash
# 使用 pip
pip install multi-agent-dialogue

# 使用 uv
uv add multi-agent-dialogue
```

### 基本使用

```bash
# 启动 MCP 服务器
mad-server --host localhost --port 8765

# 使用配置文件
mad-server --config config.json
```

## 📖 文档

详细文档请参见 [docs](docs/) 目录。

## 🛠️ 开发

### 环境设置

```bash
# 克隆仓库
git clone https://github.com/aimasteracc/multi-agent-dialogue.git
cd multi-agent-dialogue

# 安装依赖
uv sync --all-extras

# 安装 pre-commit hooks
uv run pre-commit install
```

### 运行测试

```bash
# 运行所有测试
uv run pytest

# 运行测试并生成覆盖率报告
uv run pytest --cov

# 运行属性测试
uv run pytest tests/property/
```

### 代码质量检查

```bash
# 格式化代码
uv run black src tests

# Lint 检查
uv run ruff check src tests

# 类型检查
uv run mypy src tests
```

## 🤝 贡献

欢迎贡献！请查看 [CONTRIBUTING.md](CONTRIBUTING.md) 了解详情。

## 📄 许可证

本项目采用 MIT 许可证 - 详见 [LICENSE](LICENSE) 文件。

## 👤 作者

**aimasteracc** <aimasteracc@gmail.com>

## 🌟 支持项目

如果这个项目对你有帮助，请给它一个 ⭐️！

你也可以通过 [GitHub Sponsors](https://github.com/sponsors/aimasteracc) 支持项目开发。

# aily-morning-brief

☀️ **aily 早间简报 Skill** - 每天早上自动生成今日工作简报

## 功能介绍

aily-morning-brief 是一个 aily 平台的定时推送 Skill，能够在每天早上自动为用户生成今日工作简报，包含：

- 📅 **今日日程** - 自动获取飞书日历中的今日日程安排
- 📋 **待办任务** - 展示当前未完成的任务清单
- 💾 **本地存储** - 自动保存简报便于回顾

## 功能特点

- 🚀 **自动化** - 一键配置，每日自动推送
- 📊 **结构化** - 清晰展示日程和任务
- 🔧 **可测试** - 支持手动运行测试
- 💾 **可追溯** - 自动保存历史简报

## 文件结构

```
aily-morning-brief/
├── SKILL.md           # Skill 元数据
├── scripts/
│   └── skill.py       # 核心脚本
├── README.md          # 使用说明
└── LICENSE            # MIT 协议
```

## 安装方法

### 前置要求

1. 安装 `larksuite-cli` 飞书 CLI 工具
2. 配置飞书访问 Token

### 安装步骤

1. 克隆仓库到本地：
```bash
git clone https://github.com/HiZhuJun/aily-morning-brief.git
cd aily-morning-brief
```

2. 设置可执行权限：
```bash
chmod +x scripts/skill.py
```

3. 配置环境变量：
```bash
# 设置飞书 CLI Token
export FEISHU_CLI_TOKEN="your_feishu_token_here"

# 可选：添加到 shell 配置文件中
echo 'export FEISHU_CLI_TOKEN="your_feishu_token_here"' >> ~/.bashrc
```

## 使用方法

### 手动运行测试

```bash
cd /path/to/aily-morning-brief
python3 scripts/skill.py
```

### 配置定时任务

使用 aily-schedule 配置每日早上推送：

```bash
aily-schedule create \
  --cron "0 8 * * *" \
  --prompt "运行 scripts/skill.py 生成今日早间简报并推送" \
  --name "aily-morning-brief"
```

### 配置说明

脚本支持以下环境变量配置：

| 变量名 | 说明 | 必填 |
|--------|------|------|
| `FEISHU_CLI_TOKEN` | 飞书 CLI Token | 是 |

## 输出示例

```
==================================================
  aily-morning-brief 早间简报生成器
==================================================

📋 正在进行健康检查...
✅ larksuite-cli 可用: v1.0.0

📋 正在获取今日日程...
✅ 获取到 3 个日程

📋 正在获取未完成任务...
✅ 获取到 5 个未完成任务

==================================================
  生成的早间简报
==================================================

# ☀️ 今日工作简报
**2026年04月20日 周一**

## 📅 今日日程

1. **产品周会**
   - ⏰ 10:00 - 11:00 📍 线上会议
2. **代码评审**
   - ⏰ 14:00 - 15:00
3. **1:1 对话**
   - ⏰ 16:00 - 16:30 📍 会议室A

## 📋 待办任务

1. **完成 API 文档**
   截止: 2026-04-20
2. **Review PR #123**
3. **准备演示文稿**

---
*由 aily-morning-brief 自动生成*
```

## 依赖

- Python 3.7+
- larksuite-cli

## 许可证

本项目采用 MIT 许可证 - 详见 [LICENSE](LICENSE) 文件

## 作者

**琉璃neo**

## 问题反馈

如遇问题或建议，欢迎提交 Issue 或 Pull Request

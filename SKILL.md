# aily-morning-brief

## 基本信息
- **名称**: aily-morning-brief
- **描述**: 每天早上自动生成今日工作简报，包括日程、重要消息、待办任务
- **触发词**: 早报 / 今日简报 / 早晨简报 / 每天早上推送
- **作者**: 琉璃neo

## 功能特性
- 自动获取今日日程安排
- 获取未完成的任务列表
- 生成格式美观的早间简报
- 保存简报到本地文件便于回顾
- 支持定时自动推送

## 文件结构
```
aily-morning-brief/
├── SKILL.md           # Skill 元数据
├── scripts/
│   └── skill.py       # 核心脚本
├── README.md          # 使用说明
└── LICENSE            # MIT 协议
```

## 依赖
- `larksuite-cli`: 飞书 CLI 工具
- 环境变量: `FEISHU_CLI_TOKEN` (或用户飞书 token)

#!/usr/bin/env python3
"""
aily-morning-brief 核心脚本
每天早上自动生成今日工作简报
"""

import os
import sys
import json
import subprocess
from datetime import datetime, date
from pathlib import Path

# 配置
WORKSPACE_DIR = Path("/home/gem/.aily/workspace")
MEMORY_DIR = WORKSPACE_DIR / "memory" / "work" / "daily"
FEISHU_TOKEN = os.environ.get("FEISHU_CLI_TOKEN", "")


def print_info(msg: str):
    """打印信息"""
    print(f"📋 {msg}")


def print_success(msg: str):
    """打印成功信息"""
    print(f"✅ {msg}")


def print_error(msg: str):
    """打印错误信息"""
    print(f"❌ {msg}")


def print_section(title: str):
    """打印分节标题"""
    print(f"\n{'='*50}")
    print(f"  {title}")
    print('='*50)


def check_health() -> bool:
    """健康检查：检查 larksuite-cli 是否可用"""
    print_info("正在进行健康检查...")
    try:
        result = subprocess.run(
            ["larksuite-cli", "--version"],
            capture_output=True,
            text=True,
            timeout=10
        )
        if result.returncode == 0:
            print_success(f"larksuite-cli 可用: {result.stdout.strip()}")
            return True
        else:
            print_error("larksuite-cli 不可用")
            return False
    except FileNotFoundError:
        print_error("larksuite-cli 未安装或不在 PATH 中")
        return False
    except Exception as e:
        print_error(f"健康检查失败: {e}")
        return False


def run_larksuite_cli(args: list, timeout: int = 30) -> dict:
    """运行 larksuite-cli 命令"""
    cmd = ["larksuite-cli"] + args
    env = os.environ.copy()
    if FEISHU_TOKEN:
        env["FEISHU_CLI_TOKEN"] = FEISHU_TOKEN
    
    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=timeout,
            env=env
        )
        if result.returncode == 0:
            try:
                return json.loads(result.stdout)
            except json.JSONDecodeError:
                return {"raw": result.stdout, "stderr": result.stderr}
        else:
            return {"error": result.stderr or result.stdout, "returncode": result.returncode}
    except subprocess.TimeoutExpired:
        return {"error": "命令执行超时"}
    except Exception as e:
        return {"error": str(e)}


def get_today_agenda() -> list:
    """获取今日日程"""
    print_info("正在获取今日日程...")
    
    # 获取今天和明天的日期
    today = date.today()
    from datetime import timedelta
    tomorrow = today + timedelta(days=1)
    
    # 格式化为 YYYY-MM-DD
    start_time = today.strftime("%Y-%m-%d")
    end_time = tomorrow.strftime("%Y-%m-%d")
    
    result = run_larksuite_cli([
        "calendar", "+agenda",
        "--start", start_time,
        "--end", end_time,
        "--format", "json"
    ])
    
    if "error" in result:
        print_error(f"获取日程失败: {result['error']}")
        return []
    
    # 解析日程
    events = []
    if isinstance(result, dict) and "data" in result:
        events = result.get("data", {}).get("events", [])
    elif isinstance(result, list):
        events = result
    
    print_success(f"获取到 {len(events)} 个日程")
    return events


def get_pending_tasks() -> list:
    """获取未完成的任务"""
    print_info("正在获取未完成任务...")
    
    result = run_larksuite_cli([
        "task", "+get-my-tasks",
        "--format", "json"
    ])
    
    if "error" in result:
        print_error(f"获取任务失败: {result['error']}")
        return []
    
    # 解析任务列表
    tasks = []
    if isinstance(result, dict) and "data" in result:
        tasks = result.get("data", [])
    elif isinstance(result, list):
        tasks = result
    
    # 过滤未完成的任务
    pending_tasks = []
    for task in tasks:
        if isinstance(task, dict):
            status = task.get("completed", False) or task.get("status", "")
            if status != "completed" and status != "done":
                pending_tasks.append(task)
        else:
            pending_tasks.append(task)
    
    print_success(f"获取到 {len(pending_tasks)} 个未完成任务")
    return pending_tasks


def format_time(dt_str: str) -> str:
    """格式化时间字符串"""
    if not dt_str:
        return ""
    try:
        # 尝试解析 ISO 格式时间
        dt = datetime.fromisoformat(dt_str.replace("Z", "+00:00"))
        return dt.strftime("%H:%M")
    except:
        return dt_str


def generate_brief(agenda: list, tasks: list) -> str:
    """生成早间简报"""
    today = date.today()
    today_str = today.strftime("%Y年%m月%d日")
    weekday = ["周一", "周二", "周三", "周四", "周五", "周六", "周日"][today.weekday()]
    
    brief = []
    brief.append(f"# ☀️ 今日工作简报")
    brief.append(f"**{today_str} {weekday}**")
    brief.append("")
    
    # 日程部分
    brief.append("## 📅 今日日程")
    if agenda:
        for i, event in enumerate(agenda, 1):
            if isinstance(event, dict):
                title = event.get("title", event.get("summary", "无标题"))
                start = format_time(event.get("start_time", ""))
                end = format_time(event.get("end_time", ""))
                location = event.get("location", "")
                
                time_str = f"{start} - {end}" if start else "时间待定"
                loc_str = f"📍 {location}" if location else ""
                
                brief.append(f"{i}. **{title}**")
                brief.append(f"   - ⏰ {time_str} {loc_str}")
            else:
                brief.append(f"{i}. {event}")
    else:
        brief.append("今日暂无日程安排 🎉")
    
    brief.append("")
    
    # 任务部分
    brief.append("## 📋 待办任务")
    if tasks:
        for i, task in enumerate(tasks, 1):
            if isinstance(task, dict):
                title = task.get("title", task.get("summary", str(task)))
                due = task.get("due", "")
                due_str = f"截止: {due}" if due else ""
                brief.append(f"{i}. **{title}** {due_str}")
            else:
                brief.append(f"{i}. {task}")
    else:
        brief.append("暂无待办任务 ✨")
    
    brief.append("")
    
    # 结束语
    brief.append("---")
    brief.append("*由 aily-morning-brief 自动生成*")
    
    return "\n".join(brief)


def save_brief(brief: str) -> Path:
    """保存简报到文件"""
    MEMORY_DIR.mkdir(parents=True, exist_ok=True)
    
    today = date.today().strftime("%Y-%m-%d")
    filename = f"{today}_morning_brief.md"
    filepath = MEMORY_DIR / filename
    
    filepath.write_text(brief, encoding="utf-8")
    print_success(f"简报已保存至: {filepath}")
    
    return filepath


def main():
    """主函数"""
    print_section("aily-morning-brief 早间简报生成器")
    
    # 健康检查
    if not check_health():
        print_error("健康检查失败，脚本无法继续运行")
        sys.exit(1)
    
    print()  # 空行
    
    # 获取数据
    agenda = get_today_agenda()
    tasks = get_pending_tasks()
    
    # 生成简报
    print_section("生成的早间简报")
    brief = generate_brief(agenda, tasks)
    print(brief)
    
    # 保存简报
    filepath = save_brief(brief)
    
    print_section("完成")
    print_success("今日早间简报生成完成!")
    print(f"📁 简报文件: {filepath}")
    
    return brief


if __name__ == "__main__":
    main()

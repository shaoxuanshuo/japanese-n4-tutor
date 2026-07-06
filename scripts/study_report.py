#!/usr/bin/env python3
"""
日语N4学习报告生成脚本
基于 daily .md 中形如 `x/10` 的轮次得分生成趋势报告。

用法:
    python3 study_report.py [days]

days 默认为 7，表示统计最近 N 天的日志。
记忆目录由环境变量 WORKBUDDY_MEMORY_DIR 覆盖，
未设置时回退到 当前工作目录/.workbuddy/memory。
"""
import os
import re
import sys
from datetime import datetime, timedelta

MEMORY_DIR = os.environ.get("WORKBUDDY_MEMORY_DIR", os.path.join(os.getcwd(), ".workbuddy", "memory"))


def generate_report(days=7):
    """生成学习报告：统计每日 .md 中的 'x/10' 轮次得分。"""
    today = datetime.now()
    rounds = []  # (MM-DD, correct, total)

    for i in range(days):
        date = (today - timedelta(days=i)).strftime("%Y-%m-%d")
        date_file = os.path.join(MEMORY_DIR, f"{date}.md")
        if not os.path.exists(date_file):
            continue
        with open(date_file, "r", encoding="utf-8") as f:
            content = f.read()
        for m in re.finditer(r"(\d+)/10", content):
            score = int(m.group(1))
            rounds.append((date[-5:], score, 10))

    report = (
        f"# 📊 日语N4学习报告\n\n"
        f"**生成时间**: {datetime.now().strftime('%Y-%m-%d %H:%M')}\n"
        f"**统计周期**: 近{days}天\n\n---\n\n## 📈 学习趋势\n\n"
    )

    if not rounds:
        report += (
            "暂无学习数据（未找到含 `x/10` 得分记录的 daily .md）。\n\n"
            "> 提示：练习时在 daily .md 记录如 `Round 12: 8/10` 或 `10/10` "
            "即可被本脚本统计。\n"
        )
        return report

    report += "| 日期 | 正确 | 题数 | 准确率 |\n|:-----|:----:|:----:|:------:|\n"
    total_correct = total_questions = 0
    for date, correct, total in reversed(rounds):
        acc = (correct / total * 100) if total else 0
        report += f"| {date} | {correct} | {total} | {acc:.0f}% |\n"
        total_correct += correct
        total_questions += total

    overall = (total_correct / total_questions * 100) if total_questions else 0
    report += (
        f"\n---\n\n## 📋 总体统计\n\n"
        f"| 指标 | 数值 |\n|:-----|-----:|\n"
        f"| 总轮次 | {len(rounds)} |\n"
        f"| 总题数 | {total_questions} |\n"
        f"| 总正确 | {total_correct} |\n"
        f"| 总准确率 | {overall:.0f}% |\n"
    )
    return report


if __name__ == "__main__":
    days = int(sys.argv[1]) if len(sys.argv) > 1 else 7
    print(generate_report(days))

#!/usr/bin/env python3
"""
日语N4复习提醒生成脚本
基于 data/progress.json 中的 error_words 生成复习计划（艾宾浩斯遗忘曲线）。

用法:
    python3 review_reminder.py

易错词维护在 skill 目录下的 data/progress.json 的 error_words 数组：
    [{"word": "壊れる", "reading": "こわれる", "note": "自动词/他动词对，需区分"}, ...]
"""
import os
import json
from datetime import datetime, timedelta

HERE = os.path.dirname(os.path.abspath(__file__))
PROGRESS_PATH = os.path.normpath(os.path.join(HERE, "..", "data", "progress.json"))

# 艾宾浩斯复习周期（天数）
REVIEW_INTERVALS = [1, 2, 4, 7, 15, 30]


def load_progress():
    if not os.path.exists(PROGRESS_PATH):
        return None
    with open(PROGRESS_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def generate_review_plan():
    data = load_progress()
    today = datetime.now()
    plan = (
        f"# 📚 日语N4复习提醒\n\n"
        f"**生成时间**: {today.strftime('%Y-%m-%d')}\n\n---\n\n"
        f"## 🔁 今日复习重点\n\n"
    )

    if not data or not data.get("error_words"):
        plan += (
            "暂无易错词记录。\n\n"
            "> 在 `data/progress.json` 的 `error_words` 数组中添加即可，"
            "例如：\n> `{\"word\": \"壊れる\", \"reading\": \"こわれる\", "
            "\"note\": \"自动词/他动词对，需区分\"}`\n"
        )
        return plan

    error_words = data["error_words"]
    plan += f"### 易错词回顾（{len(error_words)}词）\n\n"
    for w in error_words:
        note = w.get("note", "")
        plan += f"- {w.get('word')}（{w.get('reading')}）{(' — ' + note) if note else ''}\n"

    plan += (
        "\n> 💡 建议：遮住答案默写发音，并用词组搭配巩固。\n\n---\n\n"
        "## 🗓 复习周期（艾宾浩斯）\n\n"
        + "、".join(f"{d}天" for d in REVIEW_INTERVALS)
        + "\n"
    )
    return plan


if __name__ == "__main__":
    print(generate_review_plan())

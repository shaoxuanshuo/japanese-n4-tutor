#!/usr/bin/env python3
"""
日语N4学习进度追踪脚本
将一次练习会话以结构化 Markdown 追加写入当天的 daily .md。

用法:
    python3 track_progress.py '{"vocab_count": 10, "correct": 9, "wrong": 1, \
"new_words": ["会議", "予定"], "error_words": ["壊れる"]}'

记忆目录由环境变量 WORKBUDDY_MEMORY_DIR 覆盖，
未设置时回退到 当前工作目录/.workbuddy/memory。
"""
import json
import os
import sys
from datetime import datetime

MEMORY_DIR = os.environ.get("WORKBUDDY_MEMORY_DIR", os.path.join(os.getcwd(), ".workbuddy", "memory"))


def record_session(session_data):
    """记录学习会话到 当天.md。"""
    today = datetime.now().strftime("%Y-%m-%d")
    date_file = os.path.join(MEMORY_DIR, f"{today}.md")
    os.makedirs(os.path.dirname(date_file), exist_ok=True)

    content = f"""
## 日语学习会话 {today}

**会话时间**: {datetime.now().strftime("%H:%M")}

**词汇数**: {session_data.get('vocab_count', 0)}
**正确数**: {session_data.get('correct', 0)}
**错误数**: {session_data.get('wrong', 0)}
**准确率**: {session_data.get('accuracy', 0):.0%}

**本次新学词汇**:
{chr(10).join(['- ' + w for w in session_data.get('new_words', [])]) or '(无)'}

**本次错词**:
{chr(10).join(['- ' + w for w in session_data.get('error_words', [])]) or '(无)'}

**听力练习**: {session_data.get('listening_count', 0)} 题
"""
    with open(date_file, "a", encoding="utf-8") as f:
        f.write(content)

    print(f"✅ 已记录到 {today}.md")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        try:
            data = json.loads(sys.argv[1])
        except json.JSONDecodeError as e:
            print(f"❌ JSON 解析失败: {e}")
            print(__doc__)
            sys.exit(1)
        record_session(data)
    else:
        print(__doc__)

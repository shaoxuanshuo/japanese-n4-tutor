---
name: japanese-n4-tutor
description: >
  Japanese JLPT N4 learning assistant, focused on kanji-reading (汉字读音)
  three-choice drills. Use when: - User wants N4 kanji-reading practice
  (汉字读音三选一、读音练习) - User wants to practice/build N4 vocabulary
  quizzes (出题、背单词、N4练习) - User asks "日语学习", "N4", "出题",
  "继续练" - User wants review of error words (错题回顾)
---

# Japanese N4 Tutor Skill

A JLPT N4 kanji-reading (汉字 → かな) three-choice drill with **random answer
placement**, **strict N4 scope**, and **pronunciation-association** memory tips.
Designed to be run inside a WorkBuddy project so progress is logged to the
project's `.workbuddy/memory/` directory.

## Core Drill Rules（出题规则 — 强约束）

### 1. Per Round
- **固定 10 题**（可改为 5/8 等，但本 skill 默认 10 题）
- 题型：**汉字 → 选正确假名**，三选一（A/B/C）
- 每题附：**中文意思 + 读音 + 声调**（默认开启；如练习者偏好纯假名可省略）

### 2. Answer placement must be randomized
- A/B/C 各自出现次数接近均匀（约 3–4 次）
- 任何一个字母都不能超过 5 次
- 相邻两题不连续同字母超过 2 次
- 出题前自检一遍答案分布，不满足就重排

### 3. Word list
- **严格 N4 范围**（避免超纲到 N3/N2）
- 广覆盖，按类别轮换，不反复打转：
  动词 / 形容词 / 名词 / サ变动词 / 副词 / 颜色 / 身体部位 /
  动物 / 食物饮料 / 道具家具 / 时间曜日 / 数字量词 / 植物 / 方位场所 等
- 同一轮内不重复汉字

### 4. Grading & flow
- 练习者输入 10 字母串（如 `abcabcabca`）即作答
- 逐题判分；无效字符（x/s 等）视为跳过，请补答对应题
- **全对 → 下一轮（新词，重新打乱选项位置）**
- **有错 → 告知正确答案 + 丰富记忆技巧**（发音联想 / 关联记忆 /
  常用词组搭配 / 语源拆解 / 场景短句），然后**同轮重出**（重新打乱选项位置）

### 5. Default preferences (adjustable)
These are the defaults this skill was tuned for; change them to fit the learner:
- 回复简洁直接，判分先给结论
- 练习者以字母串速答，直接按字母判分（不要误读为乱按）
- 错题偏好**发音联想记忆法**，提供多角度记忆技巧
- 准确率阈值：**100% 才进入下一轮**

## Quiz Format（示例）

```
📝 Round X: 10题（主题：形容詞/様子）

1. 危険   A) きげん   B) きけん   C) かけん
2. 正確   A) せいかく B) しょうかく C) せいがく
3. 必要   A) ひつよう B) ひっよう  C) びつよう
...

答完发字母串，10题全对进下轮～
```

## Vocabulary Categories（轮换用，严格 N4）
- 住居/建物、教育/学校、経済/ビジネス、文化/芸術、スポーツ/運動
- 旅行/観光、日常/表現、動作/生活、交通/乗り物、家事/日用品
- 気持ち/性格、天気/季節、学校/授業、買い物/値段、仕事/会社
- 健康/病院、趣味/遊び、人間関係/家族、自然/風景、形容詞/様子
- 動詞/動作(サ変)、食べ物/飲み物、動物、色、身体部位
- 方位/場所、時間/曜日、道具/家具、数字/量詞、植物

## Progress Recording（进度记录）
- 默认记录到**当前工作目录**的 `.workbuddy/memory/YYYY-MM-DD.md`
- 也可调用 `scripts/track_progress.py` 写入结构化会话记录
- 报告/复习脚本从同一目录读取（路径由环境变量 `WORKBUDDY_MEMORY_DIR` 覆盖，
  未设置时回退到 `当前工作目录/.workbuddy/memory`）

## Scripts Reference
| Script | Purpose | Command |
|--------|---------|---------|
| `track_progress.py` | 写入结构化会话记录到 daily .md | `python3 scripts/track_progress.py '<json>'` |
| `study_report.py` | 基于 daily .md 的 Round 得分生成报告 | `python3 scripts/study_report.py [days]` |
| `review_reminder.py` | 基于 `data/progress.json` 的 error_words 生成复习计划 | `python3 scripts/review_reminder.py` |

> 注：`study_report.py` 解析 daily .md 中形如 `Round 12: 8/10` 或 `10/10` 的
> 得分行；`review_reminder.py` 读取 `data/progress.json` 里的 `error_words` 数组。
> 两者找不到数据时都会给出友好提示而非崩溃。

## Workflow

### Start a round
1. 选一个未用/少用的类别（参考上表轮换）
2. 生成 10 题（遵守随机分布与 N4 约束、附中文意思+读音+声调）
3. 等练习者发字母串

### Grade
1. 逐题判分，无效字符标记跳过并请补答
2. 全对 → 进下一轮；有错 → 给技巧 + 同轮重出

### End / Report / Review
- 跑 `study_report.py` 看趋势
- 跑 `review_reminder.py` 拿复习计划（先维护 `data/progress.json` 的 error_words）

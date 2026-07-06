# japanese-n4-tutor

一个面向 **JLPT N4** 的日语汉字读音练习 Skill，主打「汉字 → 选正确假名」三选一速答。

- **每轮固定 10 题**，三选一（A/B/C）
- **答案位置随机打乱**（A/B/C 分布均匀、相邻不连续同字母 >2 次）
- **严格 N4 范围**，按类别轮换词表
- 每题附 **中文意思 + 读音 + 声调**
- 全对才进下一轮；有错给**记忆技巧**并同轮重出
- 进度记录到项目 `.workbuddy/memory/`，配套报告 / 复习脚本

## 安装

把整个目录放到 WorkBuddy 的 skills 目录即可（用户级或项目级均可）：

```bash
# 用户级（对所有项目生效）
cp -r japanese-n4-tutor ~/.workbuddy/skills/

# 或项目级（仅当前项目）
cp -r japanese-n4-tutor <你的项目>/.workbuddy/skills/
```

放入后，对话中提到「N4 练习 / 出题 / 继续练」等即会触发。

## 目录结构

```
japanese-n4-tutor/
├── SKILL.md                 # Skill 定义与出题规则（核心）
├── README.md                # 本文件
├── LICENSE                  # MIT
├── .gitignore               # 忽略个人数据
├── scripts/
│   ├── track_progress.py    # 写入结构化会话记录到 daily .md
│   ├── study_report.py      # 基于 daily .md 的 Round 得分生成报告
│   └── review_reminder.py   # 基于 error_words 生成复习计划
└── data/
    ├── progress.example.json # 进度文件模板（可提交）
    └── progress.json         # 实际进度（被 .gitignore 忽略，勿提交）
```

## 配置

脚本通过环境变量定位记忆目录：

| 变量 | 说明 | 默认值 |
|------|------|--------|
| `WORKBUDDY_MEMORY_DIR` | 覆盖进度读取/写入目录 | `当前工作目录/.workbuddy/memory` |

不设置时，脚本自动使用**当前工作目录**下的 `.workbuddy/memory/`。

## 出题与判分流程

1. Skill 选一个未用/少用的 N4 类别，生成 10 题（三选一）
2. 你直接回复 **10 个字母**作答，例如 `abcabcabca`
   - 无效字符（如 `x`）视为跳过，会提示补答对应题
3. 逐题判分：
   - **全对** → 进入下一轮（新词，选项重新打乱）
   - **有错** → 给出正确答案 + 记忆技巧（发音联想 / 关联记忆 / 词组搭配 / 语源拆解 / 场景短句），然后**同轮重出**

### 示例

```
📝 Round 1: 10题（主题：動物）

1. 犬   A) いぬ   B) いぬぬ  C) いぬう
2. 猫   A) ねここ B) ねこ    C) ねこお
...
答完发字母串，10题全对进下轮～
```

回复 `abacb...` 即可。

## 脚本说明

### track_progress.py
将一次会话结构化写入当天 `YYYY-MM-DD.md`。

```bash
python3 scripts/track_progress.py '{"vocab_count": 10, "correct": 9, "wrong": 1, "new_words": ["会議"], "error_words": ["壊れる"]}'
```

### study_report.py
统计最近 N 天 daily .md 中形如 `x/10` 的轮次得分并生成趋势报告。

```bash
python3 scripts/study_report.py 7      # 最近 7 天（默认）
```

### review_reminder.py
读取 `data/progress.json` 的 `error_words` 数组，按艾宾浩斯周期生成复习计划。

```bash
python3 scripts/review_reminder.py
```

> 维护易错词：编辑 `data/progress.json`（提交前请恢复为示例，或用 `progress.example.json` 覆盖），
> 例如 `{"word": "壊れる", "reading": "こわれる", "note": "自动词/他动词对，需区分"}`。

## 默认偏好（可调整）

Skill 内置了一些交互默认偏好，可按学习者习惯修改：

- 回复简洁直接，判分先给结论
- 以字母串速答，直接按字母判分
- 错题用**发音联想记忆法**，多角度给技巧
- 准确率阈值：**100% 才进下一轮**

## License

[MIT](./LICENSE)

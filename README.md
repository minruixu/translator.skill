# translator.skill

> *"翻译软件翻了一晚上，翻出来的东西连谷歌都不认识。"*

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](https://python.org)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-Skill-blueviolet)](https://claude.ai/code)
[![AgentSkills](https://img.shields.io/badge/AgentSkills-Standard-green)](https://agentskills.io)

&nbsp;

你用翻译软件翻论文，翻出来导师说"这不是人话"？
你跟老外开会，说完 "we should align" 对面脸都绿了？
你领导说"这个需求很简单"，你到现在不知道是夸你还是埋你？
你想发个朋友圈，但翻成英文之后那个味儿全没了？
你把 GPT 的回答给同事看，同事说"能不能说人话"？

**别翻字，翻灵魂。欢迎使用赛博翻译官。**

&nbsp;

不是翻译器。是语言的变形金刚。

翻准只是基本功。这个 Skill 翻四层——**语义、语气、语境、身份感**。
你可以让鲁迅帮你写周报，让马斯克帮你怼产品经理，让罗翔帮你分析租房纠纷，
把领导的画饼话术翻成人话，把正经论文翻成互联网黑话，
把 GPT 的"Great question!"翻成 Claude 的"I think..."。

[English](README_EN.md) · [安装](#安装) · [使用方法](#使用方法) · [五种模式](#五种模式) · [Demo](#demo)

&nbsp;

---

## 它做什么

| 能力 | 一句话解释 | 好玩程度 |
|------|-----------|---------|
| **可信翻译** | 不确定就联网搜，搜完再翻，翻完还标置信度 | ⭐ 严肃但靠谱 |
| **母语化表达** | "This is unacceptable" 翻成 "这搁谁谁不急" | ⭐⭐ 实用 |
| **潜台词/黑话解码** | 你领导说"你看着办" = "出了事你背锅" | ⭐⭐⭐ 社畜必备 |
| **口吻迁移** | 鲁迅帮你骂加班，罗翔帮你评外卖被偷 | ⭐⭐⭐⭐ 全场最佳 |
| **AI 风格互译** | GPT → Claude → DeepSeek → Kimi，各有各的毛病 | ⭐⭐⭐⭐ 很有病（褒义） |

### 为什么不用普通翻译

| 普通翻译 | 这个 Skill |
|----------|-----------|
| 翻完你还得改 | 翻完就是人话 |
| 术语靠猜 | 不确定就联网搜，搜完缓存，下次秒出 |
| "这个产品很好" 只能翻成 "This product is very good" | 还能翻成 "这产品 yyds，DNA 动了" |
| 不认识"蚌埠住了" | 不仅认识，还能告诉你来源、语气、以及用文言文怎么说 |
| AI 输出千篇一律 | 能把 GPT 的热情洋溢转成 DeepSeek 的冷淡高效 |

---

## 安装

### Claude Code

> **重要**：Claude Code 在 git 仓库根目录的 `.claude/skills/` 找 Skill。确保在正确位置操作。

```bash
# 安装到当前项目（在 git 仓库根目录运行）
mkdir -p .claude/skills
git clone https://github.com/YOUR_USERNAME/translator-skill .claude/skills/translator

# 或全局安装（所有项目可用）
git clone https://github.com/YOUR_USERNAME/translator-skill ~/.claude/skills/translator
```

### OpenClaw

```bash
git clone https://github.com/YOUR_USERNAME/translator-skill ~/.openclaw/workspace/skills/translator
```

> **零依赖安装。** 不用 `pip install` 任何东西。术语缓存和翻译历史用纯 JSON 存储，无外部依赖。

详细说明见 [INSTALL.md](INSTALL.md)。

---

## 使用方法

在 Claude Code 里直接说：

```
/translate
```

或者——更好玩的用法——用自然语言触发：

```
用鲁迅的口吻说：今天加班到很晚
"蚌埠住了" 是什么意思
帮我把这段话翻译成互联网黑话
用 GPT 风格回答：什么是量子计算
领导说"公司很看好你"到底什么意思
如果乔布斯介绍这个功能会怎么说
translate this email into professional English
```

输入参数自动识别，你也可以手动指定：

| 参数 | 说明 | 示例 |
|------|------|------|
| `persona` | 口吻/人物 | "鲁迅"、"Musk"、"GPT" |
| `scene` | 场景转换方向 | "正经→黑话"、"领导→人话" |
| `platform` | 平台语感 | "小红书"、"知乎"、"LinkedIn" |
| `search` | 联网搜索 | 默认自动（不确定就搜） |

---

## 五种模式

### Mode 1: Verified Translation — 可信翻译

> "翻不对不如不翻。"

跨语言翻译，但每个术语都有据可查。不确定的词直接联网搜索官方翻译，搜完缓存到本地术语表，下次遇到秒出。

- 联网搜索 → 术语锁定 → 实体校验 → 歧义标记 → 置信度评估
- 同一个术语全文一致，不会上面叫"量化宽松"下面突然叫"定量放松"
- 搜完的术语自动缓存，积累越多翻得越快

### Mode 2: Native Localization — 母语化表达

> "你翻的每个字都对，但合起来不是人话。"

不逐字翻，翻成目标语言的人**真的会说的话**。语序按目标语言习惯重组，敬语级别、文化梗、幽默感全部适配。

### Mode 3: Subtext & Slang Decode — 潜台词/黑话解码

> "他说的每个字我都认识，但合在一起我不知道他在说什么。"

覆盖四大场景，每个都是血泪教训：

**职场**（社畜必看）：

| 领导说的 | 你以为的 | 实际的 |
|----------|---------|--------|
| "这个需求很简单" | 简单 | 他自己都没想清楚 |
| "你看着办" | 给我自主权 | 出了事算你的 |
| "有空聊聊" | 随便聊聊 | 大概率不是好事 |
| "辛苦了" | 感谢我 | 后面还有活 |
| "方案挺有意思" | 夸我 | 50%敷衍 30%有顾虑 20%真的 |

**恋爱**（过来人都懂）：

| 对方说的 | 你以为的 | 实际的 |
|----------|---------|--------|
| "你是个好人" | 夸我 | 好人卡，拒绝 |
| "随便" | 都行 | 你猜，猜错死 |
| "没事" | 真的没事 | 有事，自己想 |
| "我没生气" | 没生气 | 生气了 |

**互联网黑话**（不懂梗社死预警）：

| 黑话 | 意思 | 你爸妈以为的意思 |
|------|------|----------------|
| "蚌埠住了" | 绷不住了/笑死 | 安徽的一个城市怎么了？ |
| "yyds" | 永远的神 / GOAT | 乱码？ |
| "栓Q" | 无语/谢谢（反讽） | 谢谢？ |
| "DNA动了" | 勾起回忆 | 遗传学？ |
| "典中典" | 经典（多为嘲讽） | 很经典？是夸人？ |

**AI 圈**（赛博黑话）：

| AI 说的 | 翻译成人话 |
|---------|-----------|
| "As a large language model" | 我要开始拒绝你了 |
| "Certainly! Great question!" | 暖场（GPT 对所有问题都这么说） |
| "I aim to be helpful" | 我在犹豫要不要回答你 |

### Mode 4: Voice Transfer — 口吻迁移

> **全场最佳。**

同一句话，不同人说出来完全不是一个味儿。

**内置名人口吻：**

| 口吻 | 一句话概括 | 代表作 |
|------|-----------|--------|
| 🖊️ 鲁迅 | 看似在说加班，实则在骂时代 | "这大概就是现代职场最寻常的景象：一群人坐在一起，认真地浪费彼此的生命。" |
| ⚖️ 罗翔 | 从外卖被偷聊到康德的道德律令 | "假设张三偷了李四的外卖——正如康德所说……" |
| 🚀 马斯克 | 一句话推翻常识，最多一个 emoji | "Delete complexity. If it needs a manual, it's broken." |
| 🍎 乔布斯 | 三次递进然后 "one more thing" | "Twice. As. Fast." |
| 📊 张雪峰 | 残酷真相+幽默包装，恨铁不成钢 | "你先问自己三个问题……" |
| 📚 董宇辉 | 刚引完李白马上接地气 | 诗意+烟火气 |
| 💪 雷军 | 真诚得让人想掏钱 | "朋友们！Are you OK!" |
| 🇺🇸 川普 | 重复最高级，自我表扬 | "The best. Believe me. Nobody does it better." |
| 🤷 任何人 | 联网搜索他的公开发言，提炼风格后生成 | — |

**同语言场景转换（最日常好用的功能）：**

| 方向 | 举个例子 |
|------|---------|
| 正经→黑话 | "产品体验很好" → "这产品 yyds，DNA 动了" |
| 领导→人话 | "公司很看好你" → "要给你加活了" |
| 甲方→人话 | "简单改一下" → "推翻重做" |
| 古文→网络 | "不以物喜不以己悲" → "佛系，纯纯的" |
| 学术→人话 | "呈现显著正相关" → "越多越好" |
| 人话→学术 | "吃得多胖得快" → "热量摄入与体重增长之间存在显著正相关" |

**平台语感**——同一句"今天去了一家好吃的店"：

| 平台 | 它会变成 |
|------|---------|
| 小红书 | "姐妹们！！！这家店绝了🔥 不允许还有人没去过😭 建议先收藏⭐" |
| 朋友圈 | "周末探店，味道不错👍" |
| B站 | "up主今天去了家店，进去直接DNA动了（不是" |
| 知乎 | "作为一个在餐饮行业从业十年的人，这家店最大的亮点在于其食材供应链的稳定性……" |
| LinkedIn | "Inspired by an incredible dining experience today. Excellence is in the details. #leadership" |
| 豆瓣 | "一家不算太知名的小店，装修普通，但食物有种让人安静下来的力量。适合一个人去。" |

### Mode 5: AI-to-AI Translation — AI 风格互译

> "每个 AI 都有自己的口音，就像每个城市都有自己的方言。"

| AI | 开场白 | 风格 | 情绪 |
|----|--------|------|------|
| GPT | "Great question!" | 全面、列表、热情 | 永远阳光的同事 |
| Claude | "I think..." | 段落式、承认不确定 | 深思熟虑的朋友 |
| Gemini | （直入） | 精练、数据驱动 | Google 味 |
| DeepSeek | （上来就写代码） | 代码块+短解释 | 工程师气质 |
| Kimi | "你好呀~" | emoji 断句、括号吐槽 | 热心年轻网友 |
| 文心 | "关于您的问题" | 百科式展开 | 端庄官方 |

同一个问题"为什么有人喜欢深夜吃泡面"：
- **GPT**："Great question! This fascinating phenomenon touches on psychology, biology, and culture... Feel free to ask more! 😊"
- **Claude**："核心原因可能不是饿——而是深夜那种独处的氛围让人想要一点小小的仪式感。"
- **DeepSeek**："两个原因：1. 深夜代谢率下降，高碳水满足感更强；2. 泡面准备成本最低。"
- **Kimi**："哈哈说白了就是深夜那个氛围到了嘛！🍜（虽然第二天可能会肿"

---

## Demo

### 场景一：潜台词解码

```
User            ❯ 领导说"这个需求很简单，你看着做就行"，什么意思？

translator.skill ❯ 字面：需求简单，你自己搞。
                   真相：50% 他自己没想清楚，30% 想让你别觉得难（但其实
                   很难），20% 真的简单。"看着做" = 他不想背锅。
                   安全操作：先出个简单方案确认范围，别直接动手。
```

### 场景二：名人口吻迁移

```
User            ❯ 用鲁迅的口吻说：今天的会开得太长了

translator.skill ❯ 我参加过许多会议，长的，短的，有意义的，无意义的。
                   然而今天这场，它漫长到让人忘记了时间的存在——不是因为
                   充实，而是因为空洞。发言者们轮流说着正确的废话，听众们
                   轮流看着手机。这大概就是现代职场最寻常的景象：一群人
                   坐在一起，认真地浪费彼此的生命。
```

### 场景三：同一句话不同平台

```
User            ❯ 把"今天去了一家好吃的店"翻译成各平台版本

translator.skill ❯ 小红书：姐妹们！！！这家店绝了🔥 我直接封为年度TOP1‼️
                   朋友圈：周末探店，味道不错👍
                   B站：  up主今天去了家店，进去直接DNA动了（不是
                   知乎：  作为一个在餐饮行业从业十年的人……
                   豆瓣：  一家不算太知名的小店，但食物有种让人安静下来的力量。
```

### 场景四：AI 风格互转

```
User            ❯ 用 Kimi 风格回答：什么是量子计算

translator.skill ❯ 你好呀~ 量子计算简单来说就是用量子力学的黑魔法来算东西🧙
                   普通电脑用0和1，量子电脑的qubit可以同时是0又是1
                  （薛定谔的猫！）听起来很酷对吧？不过现在还挺早期的啦，
                   别被营销号忽悠了哈~
```

---

## 项目结构

```
translator.skill/
├── SKILL.md                     # Skill 入口（AgentSkills 标准 frontmatter）
├── prompts/                     # Prompt 模板
│   ├── verified_translation.md  #   Mode 1: 可信翻译
│   ├── native_localization.md   #   Mode 2: 母语化表达
│   ├── subtext_decode.md        #   Mode 3: 潜台词/黑话解码
│   ├── voice_transfer.md        #   Mode 4: 口吻迁移
│   ├── ai_translation.md        #   Mode 5: AI 风格互译
│   ├── terminology_grounding.md #   跨模式：术语锁定
│   └── quality_check.md         #   跨模式：质量检查
├── tools/                       # 持久化工具（纯 Python，零依赖）
│   ├── glossary_manager.py      #   术语表 JSON 缓存
│   └── history_manager.py       #   翻译历史 JSONL 存储
├── cache/                       # 持久化数据（gitignored）
├── README.md                    # ← 你在这里
├── README_EN.md
├── INSTALL.md
└── LICENSE
```

---

## 注意事项

- **不确定就搜**：这个 Skill 会让 LLM 调用自带的联网搜索，不自己实现搜索脚本
- **名人风格 ≠ 冒充名人**：提炼的是公开表达风格，不是假装是那个人
- **潜台词分析是概率推断**：标注为"常见解读"而非事实，别拿来当证据吵架
- **术语缓存会越来越准**：用得越多，术语表越丰富，翻译越快越稳
- **零依赖**：不需要 `pip install` 任何东西，开箱即用

---

## 灵感来源

- [colleague-skill](https://github.com/titanwings/colleague-skill) — 把同事蒸馏成 AI Skill
- [ex-skill](https://github.com/therealXiaomanChu/ex-skill) — 把前任蒸馏成 AI Skill
- [crush-skills](https://github.com/xiaoheizi8/crush-skills) — Crush 数字永生

> 感谢这些项目的作者们。你们让"赛博永生"成了一种创作范式。

---

MIT License

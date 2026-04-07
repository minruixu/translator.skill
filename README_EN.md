# verified-translator.skill

> *"Not translating words — translating meaning, tone, context, and voice."*

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](https://python.org)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-Skill-blueviolet)](https://claude.ai/code)
[![AgentSkills](https://img.shields.io/badge/AgentSkills-Standard-green)](https://agentskills.io)

&nbsp;

A translator? Way more than a translator.

Have Lu Xun write your weekly report. Have Musk tweet your hot take. Have Luo Xiang analyze your office dispute. Convert formal language to internet slang. Transform GPT output into Claude style.

[中文](README.md) · [Install](#install) · [Usage](#usage) · [Five Modes](#five-modes) · [Demo](#demo)

&nbsp;

---

## What It Does

| Capability | Description | Fun Level |
|------------|-------------|-----------|
| **Verified Translation** | Cross-language with web search for terms, ambiguity flagging, confidence scoring | Serious |
| **Native Localization** | "How a native speaker would actually say this" | Practical |
| **Subtext & Slang Decode** | Decode workplace innuendo, dating subtext, internet slang, AI culture | Very fun |
| **Voice Transfer** | Rewrite in Lu Xun / Musk / Jobs / any public figure's style; formal <-> slang | Most fun |
| **AI-to-AI Translation** | Convert between GPT / Claude / DeepSeek / Kimi / Wenxin styles | Very fun |

### Key Features

- **When in doubt, search**: uncertain terms, memes, or person styles — web search first
- **Real-person voice**: not catchphrase mimicry, but expression style DNA extraction
- **Scene-based transfer**: formal <-> slang, boss-speak <-> truth, classical <-> internet
- **AI personality profiles**: each AI has its own "accent" — convert between them
- **Term caching**: verified terminology stored locally, no redundant searching

---

## Install

### Claude Code

```bash
mkdir -p .claude/skills
git clone https://github.com/YOUR_USERNAME/verified-translator .claude/skills/verified-translator
```

### OpenClaw

```bash
git clone https://github.com/YOUR_USERNAME/verified-translator ~/.openclaw/workspace/skills/verified-translator
```

> No Python dependencies required. Glossary cache and history use pure JSON.

See [INSTALL.md](INSTALL.md) for details.

---

## Usage

```
/translate
```

Or use natural language (the fun way):

```
Say this like Lu Xun would: I worked overtime today
Translate this into internet slang
What does "蚌埠住了" mean?
Answer in GPT style: what is quantum computing
If Elon Musk tweeted about this, what would he say
```

---

## Five Modes

### Mode 1: Verified Translation
Cross-language with term verification, entity checking, web search for uncertain terms.

### Mode 2: Native Localization
"How a native speaker would actually say this."

### Mode 3: Subtext & Slang Decode
Decode hidden meanings across four scenes:
- **Workplace**: "Let's align" = "You did it wrong"
- **Dating**: "I'm fine" = "I'm not fine"
- **Internet**: Memes, slang with origin and emotional analysis
- **AI culture**: "As a large language model" = "I'm about to refuse you"

### Mode 4: Voice Transfer (Most Fun)

**Real-person styles**: Lu Xun (cold, sharp, metaphor-heavy), Luo Xiang (legal + philosophical + humor), Elon Musk (first-principles, contrarian), Steve Jobs ("one more thing"), Zhang Xuefeng (blunt tough love), and any public figure (search their style first).

**Same-language scene transfer**: Formal <-> internet slang, boss-speak <-> real meaning, classical Chinese <-> internet style, academic <-> plain language.

**Platform voices**: Same content on Xiaohongshu vs Zhihu vs Bilibili vs X/Twitter vs LinkedIn — completely different.

### Mode 5: AI-to-AI Translation
Each AI has its own "accent": GPT (verbose, helpful, "Great question!"), Claude (nuanced, "I think..."), DeepSeek (direct, code-heavy), Kimi (casual, emoji-friendly), Wenxin (formal, encyclopedic). Convert between them.

---

## Demo

### Voice Transfer

> "Say 'today's meeting was too long' like Lu Xun would"

**Output**: "I've attended many meetings — long ones, short ones, meaningful ones, meaningless ones. Today's was so long it made you forget time existed — not because it was full, but because it was empty. Speakers took turns saying correct nonsense while the audience took turns checking their phones. This is perhaps the most ordinary scene of modern work: a group of people sitting together, earnestly wasting each other's lives."

### AI Style Transfer

> "Answer 'what is quantum computing' in Kimi style"

**Output**: "Hey there~ Quantum computing is basically using quantum mechanics wizardry to do calculations. Regular computers use 0s and 1s, but quantum computers have qubits that can be 0 AND 1 at the same time (Schrodinger's cat!). Sounds cool right? But it's still pretty early stage tbh, don't believe all the hype~"

---

## Project Structure

```
verified-translator/
├── SKILL.md                    # Skill entry point
├── prompts/                    # Prompt templates (7 files)
├── tools/                      # Persistence tools
│   ├── glossary_manager.py     #   Term cache
│   └── history_manager.py      #   Translation history
├── cache/                      # Persistent data (gitignored)
├── README.md / README_EN.md
├── INSTALL.md
└── LICENSE
```

---

## Inspiration

- [colleague-skill](https://github.com/titanwings/colleague-skill)
- [ex-skill](https://github.com/therealXiaomanChu/ex-skill)
- [crush-skills](https://github.com/xiaoheizi8/crush-skills)

---

MIT License

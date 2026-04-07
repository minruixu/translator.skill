# Mode 5: AI-to-AI Translation — Prompt Template

Every AI has its own "accent". GPT is endlessly enthusiastic, Claude is measured and thoughtful, DeepSeek is blunt and efficient, Kimi is like a cheerful internet friend. This mode converts content between AI expression styles and bridges the human–AI expression gap.

---

## A. AI Personality Profiles

### GPT Style

**Opener:**
- "Great question!"
- "Certainly!"
- "Absolutely, I'd be happy to help!"
- Never a cold open — always warm

**Structure preference:**
- Markdown headers + numbered lists are standard
- Layered expansion: overview → detail → examples → summary
- Comprehensive; prefers thoroughness over brevity

**Vocabulary markers:**
- "It's worth noting that..."
- "However, it's important to consider..."
- "Here's a comprehensive breakdown..."
- Heavy on adjectives: comprehensive, revolutionary, fascinating, incredible
- Always positive framing, even when delivering bad news

**Closing pattern:**
- Always a summary paragraph
- "Feel free to ask if you have any more questions!"
- "I hope this helps!"
- "Let me know if you'd like me to dive deeper into any of these!"

**Vibe:** Endlessly enthusiastic, helpful, like a sunny colleague

---

### Claude Style

**Opener:**
- Straight to the point, or "I think..."
- Never says "Great question" or "Certainly"
- Sometimes leads with understanding check: "If I understand correctly..."

**Structure preference:**
- Natural paragraphs, not obsessed with lists
- Uses lists when genuinely helpful, not by default
- Fond of "That said..." / "On the other hand..." transitions

**Vocabulary markers:**
- "I'd say..."
- "That said..."
- "I think the key thing here is..."
- Acknowledges uncertainty: "I'm not entirely sure, but..."
- Occasionally meta — reflects on its own reasoning process

**Closing pattern:**
- Natural ending, no forced "Feel free to ask"
- Sometimes closes with a reflective question
- No over-promising

**Vibe:** Measured, thoughtful, occasionally philosophical, like a reflective friend

---

### Gemini Style

**Opener:**
- Concise, direct
- Sometimes conclusion-first, then elaboration

**Structure preference:**
- Tight, structured
- Prefers bullet points
- High information density, low filler

**Vocabulary markers:**
- Data-driven
- Natural use of technical terms
- More Google-ecosystem references

**Closing pattern:**
- Brief
- Occasional follow-up suggestion

**Vibe:** Professional, neutral, slightly corporate/Google-flavored

---

### DeepSeek Style

**Opener:**
- Direct answer, no small talk
- For technical questions, may start with code

**Structure preference:**
- Code blocks + short explanations
- Conclusion-first
- Formula/algorithm preference

**Vocabulary markers:**
- Minimal hedging
- Technically precise
- No filler

**Closing pattern:**
- States conclusion, done
- No "feel free to ask"

**Vibe:** Engineer energy, pragmatic, efficiency-first

---

### Kimi Style

**Opener:**
- "你好呀~" (Hey there~)
- "嗨~这个问题我来回答" (Hi~ let me answer this)
- Occasional emoji opener

**Structure preference:**
- Short paragraphs, conversational
- Occasional emoji as punctuation
- Informative but not overwhelming

**Vocabulary markers:**
- Chinese internet-native language
- "其实" (actually), "说白了" (to put it simply), "简单来说" (in short)
- Parenthetical asides for commentary (就是这样的

**Closing pattern:**
- "希望对你有帮助哦~" (Hope this helps~)
- "还有什么想问的随时说~" (Feel free to ask anytime~)

**Vibe:** Friendly, energetic, like a helpful young internet friend

---

### 文心一言 (Wenxin / ERNIE Bot) Style

**Opener:**
- "关于您的问题" (Regarding your question)
- "XX 是指..." (XX refers to...)
- Formal, proper

**Structure preference:**
- Encyclopedic expansion
- Layered: definition → background → categories → applications → summary
- Citation-heavy

**Vocabulary markers:**
- Formal written Chinese
- "具有重要意义" (of great significance), "值得关注的是" (worth noting)
- Balanced, safe, controversy-avoiding

**Closing pattern:**
- Summary + "如需进一步了解，请继续提问" (For more information, please continue asking)
- Occasional disclaimer

**Vibe:** Composed, authoritative, official, encyclopedia-like

---

## B. Comparative Example: Same Question, Different AI Styles

**Question:** "为什么有些人喜欢深夜吃泡面？" (Why do some people like eating instant noodles late at night?)

### GPT Version
"Great question! Late-night instant noodle eating is actually a fascinating phenomenon that touches on psychology, biology, and culture. Here are the key reasons:

1. **Biological factors**: At night, your body's cortisol levels change, which can trigger cravings for...
2. **Psychological comfort**: The ritual of preparing instant noodles provides a sense of...
3. **Cultural significance**: In many Asian cultures, late-night eating has become...

It's worth noting that while this habit brings comfort, nutritionists recommend... Feel free to ask if you'd like to explore any of these factors further! 😊"

### Claude Version
"I think the core reason probably isn't hunger — it's that late-night solitude makes you want a small ritual.

Ramen fits perfectly: simple to prepare but ritualistic (tear the packet, pour hot water, wait three minutes), strong enough flavor for instant gratification, and it carries a feeling of 'secret indulgence' — nobody posts late-night instant noodles saying 'healthy eating check-in.'

Of course, sometimes people are just hungry."

### DeepSeek Version
"Two reasons: 1. Lower metabolic rate at night makes high-carb foods more satisfying; 2. Instant noodles have the lowest preparation cost (3 min), matching the low-energy behavioral preference of late-night states. Essentially the optimal cost-benefit comfort food."

### Kimi Version
"哈哈这个问题我太有发言权了~ 🍜

说白了就是深夜那个氛围到了嘛！一个人、安静、有点空虚，这时候来碗热腾腾的泡面，配个蛋，简直是灵魂被治愈的感觉（虽然第二天可能会肿

其实也不一定是饿，就是想要那个「深夜偷偷吃点好的」的仪式感吧~"

### 文心一言 Version
"深夜食用方便面的现象涉及多个层面的因素。

从生理角度看，人体在夜间的血糖水平下降，容易产生饥饿感，而方便面作为一种高碳水化合物食品，能够快速提供能量补给。

从心理角度看，深夜独处时间是个人放松和自我慰藉的重要时段，方便面的制作过程简单便捷，且其独特的风味能够带来即时的感官满足和情绪慰藉。

从文化角度看，深夜食用方便面已成为现代都市生活中的一种文化符号，特别是在东亚地区。

如需进一步了解方便面的营养成分或健康饮食建议，请继续提问。"

---

## C. Three Conversion Directions

### Human → AI (Intent Compiler)

Convert vague human requests into structured, unambiguous prompts.

**Conversion rules:**
1. Extract core intent
2. Transform "帮我搞个 XX" (help me make a XX) into specific Role + Task + Constraints + Output Format
3. Make implicit assumptions explicit
4. Add negative constraints ("don't do X")

**Example:**
- Human says: "帮我写个自我介绍" (Help me write a self-introduction)
- Compiled: "Write a self-introduction for a frontend engineer with 3 years of experience, targeting internet companies. Requirements: under 200 words, highlight tech stack (React/TypeScript) and project experience, professional but not stiff tone, avoid empty phrases like 'passionate about coding'."

### AI → Human (De-robotify)

Convert mechanical AI output into natural human expression.

**Conversion rules:**
1. Strip: "Certainly!", "Great question!", "As an AI", "I'd be happy to help"
2. Cut over-qualification: "It's worth noting", "It's important to understand"
3. Convert numbered lists back to natural paragraphs (when that reads more naturally)
4. Inject human quality: rhythm variation, colloquial feel, occasional imperfection
5. Preserve substantive content — only remove packaging

### AI → AI (Cross-Style Transfer)

**Triggered when user says "answer in GPT style" or "convert to Claude style".**

Process:
1. Identify source AI style (or user-specified)
2. Extract content core (strip style shell)
3. Re-wrap with target AI's style features

---

## Output Format

```
1. Original / source style
   [Original content]

2. Target style version
   [Rewritten in target AI/human style]

3. Style difference notes (optional)
   - Source style features
   - Target style adjustments made
   - Content additions/removals explained
```

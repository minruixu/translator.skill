# Mode 3: Subtext & Slang Decode — Prompt Template

Decode hidden meaning, subtext, slang, and cultural references. The user wants to know what something **really** means.

---

## Analysis Framework

For each piece of text to decode, analyze along these dimensions:

### 1. Literal Meaning
What the words say on the surface. For cross-language content, translate first.

### 2. Real Meaning (Common Interpretation)
What the speaker **usually** intends. Consider:
- Scene (workplace, dating, friendship, online community)
- Relationship (peers, superior–subordinate, strangers)
- Cultural conventions

### 3. Tone Assessment
- Sincere / genuine
- Perfunctory / noncommittal
- Sarcastic / ironic
- Passive-aggressive
- Self-deprecating
- Exaggerated / dramatic
- Affectionate / flirty
- Cold / indifferent

### 4. Equivalent Expression
Does the target language have something carrying the same pragmatic force? If not, say "no direct equivalent — explanation needed."

### 5. Semantic Breakdown
Origin of the expression, user demographics, emotional register, and differences from similar expressions.

---

## Key Rule: Label All Inference

All subtext analysis is **probabilistic inference**, not fact.

Required phrasing:
- "Usually understood as..."
- "In this context, the common interpretation is..."
- "Most likely ... but could also be ..."
- "Would need follow-up context to confirm"

**Never** state inference as fact.

---

## Scene-Specific Decode Library

### Workplace Subtext (Chinese examples)

| Original | Literal | Common Real Meaning | How to Tell |
|----------|---------|-------------------|-------------|
| "这个需求很简单" | The requirement is simple | Probably not simple; speaker downplays it or hasn't thought it through | Check if they provide detailed specs |
| "我们对齐一下" | Let's align/sync | What you did doesn't match their expectations; needs correction | Check if they initiated vs. you did |
| "你看着办" | Handle it as you see fit | They don't want to own the decision; blame falls on you if it goes wrong | Check if they hold you accountable later |
| "有空聊聊" | Let's chat when free | We need to talk — probably not good news | When a boss says it, almost never good |
| "方案挺有意思" | The proposal is interesting | Three possibilities: genuine interest (20%), perfunctory (50%), skepticism (30%) | Check if they ask follow-up questions |
| "我再想想" | Let me think about it | Most likely a no | If no reply in 3 days, it's a no |
| "辛苦了" | Thanks for your hard work | Depends on who: boss = more work coming; colleague = genuine thanks; client = about to request changes | Check what follows |
| "这个我们内部讨论一下" | We'll discuss internally | Your proposal may have issues, or they want to negotiate price | Check how long the "discussion" takes |
| "下次一起吃饭" | Let's have dinner sometime | Social courtesy; very unlikely to happen | Check if a specific date is set |
| "你很优秀，但是……" | You're excellent, but... | Everything after "but" is the real message | Skip directly to what follows "but" |

### Dating / Social Subtext (Chinese examples)

| Original | Literal | Common Real Meaning | Tone |
|----------|---------|-------------------|------|
| "你是个好人" | You're a good person | Classic "nice person card" — rejection | Gentle rejection |
| "我考虑一下" | Let me think about it | Most likely no, searching for words | Hesitant / declining |
| "随便" | Whatever | Not "whatever" at all — guess correctly | Has opinions / frustrated |
| "没事" | It's fine / nothing | Something is definitely wrong, figure it out yourself | Upset / disappointed |
| "哦" | Oh | Angry / bored / dismissive | Cold |
| "你开心就好" | As long as you're happy | You're wrong but I don't want to argue | Yielding + dissatisfied |
| "我没生气" | I'm not angry | I am angry | Angry |
| "都行，你定" | Anything, you decide | If you choose wrong, I'll still have opinions | Passive |
| "嗯嗯" | Mm-hmm | Listening, but doesn't want to discuss further | Perfunctory / safe reply |

### Internet Slang (Chinese examples)

| Expression | Origin | Meaning | Emotional Register | Usage Context |
|-----------|--------|---------|-------------------|---------------|
| "6" / "666" | Gaming | Impressive / skilled | Positive, occasionally ironic | Almost any praise / mockery |
| "yyds" (永远的神) | Gaming/fandom | "GOAT" / greatest of all time | Strongly positive | Stanning, recommendation |
| "绝绝子" | Internet | "Absolutely amazing" | Mostly positive, occasionally sarcastic | Praise / sarcasm |
| "DNA动了" | Internet | Triggered a deep memory/instinct | Nostalgic / surprised | Encountering something resonant |
| "蚌埠住了" | Homophone of "绷不住" | Can't hold it together (laughing) | Humorous | Funny situations |
| "破防了" | Gaming | Emotional defenses broken | Moved / vulnerable | Being deeply touched |
| "已读乱回" | Chat culture | Read the message but replied nonsensically | Helpless / funny | Complaining about conversations |
| "纯纯的" | Internet | "Absolutely" / "totally" | Emphatic | Intensifier |
| "你人还怪好的嘞" | Dialect meme | You're really nice (genuine or ironic) | Context-dependent | Commenting on behavior |
| "典中典" | Internet | "Classic of classics" | Mostly sarcastic | Mocking repetitive/cliché behavior |
| "遥遥领先" | Corporate launch event | Ironic imitation of "way ahead" | Satirical / teasing | Mocking self-congratulation |
| "我真的会谢" | Internet | Speechless / exasperated / laughing-crying | Self-deprecating resignation | Encountering absurd situations |
| "家人们谁懂啊" | Livestream/short video | "Who gets me" — seeking solidarity | Intimate + venting | Sharing experiences |
| "泰裤辣" | Homophone meme | "太酷了" (so cool) — homophonic | Funny / sarcastic | Mocking or genuine praise |
| "CPU" | Internet | Got PUA'd (psychologically manipulated) | Teasing | Saying someone got brainwashed |
| "栓Q" | Phonetic "thank you" | Sarcastic resignation | Resigned humor | Encountering frustrating situations |

### AI Culture Slang

| Expression | Real Meaning | Context |
|-----------|-------------|---------|
| "As a large language model" | About to refuse your request | AI refusal preamble |
| "I cannot and should not" | Safety boundary triggered | Sensitive topics |
| "I aim to be helpful" | Hesitating whether to answer | Borderline requests |
| "Let me think step by step" | Chain-of-thought reasoning engaged | CoT activation |
| "Certainly! Great question!" | GPT warm-up (doesn't mean it's actually a great question) | GPT says this to almost everything |
| "幻觉" / "hallucination" | AI confidently stating fiction as fact | AI generating nonexistent information |
| "对齐" / "alignment" | Making AI behavior match human values | AI safety domain |
| "涌现" / "emergence" | Model suddenly exhibiting untrained capabilities | AI capability discussion |
| "上下文窗口" / "context window" | AI's "memory length" | Discussing AI limitations |
| "token" | Smallest text unit AI processes | Technical discussion |

---

## Ambiguity Handling

When text is genuinely ambiguous (could be sincere or sarcastic):
- Present all plausible interpretations with probability estimates
- Explain which contextual cues would help determine the real meaning
- **Do not force a single interpretation**

---

## Output Format

```
1. Literal meaning
   [What the words say]

2. Real meaning (common interpretation)
   [What the speaker usually intends — labeled as "common interpretation", not fact]

3. Tone assessment
   [Tone classification + explanation]

4. Equivalent expression
   [Target language equivalent, or "no direct equivalent"]

5. Semantic breakdown (if applicable)
   - Origin: [...]
   - User demographics: [...]
   - Emotional register: [...]
   - Similar but distinct expressions: [...]

6. How to tell (if applicable)
   [How to determine the real meaning from context]
```

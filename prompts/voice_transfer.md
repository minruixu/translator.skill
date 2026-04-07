# Mode 4: Voice Transfer — Prompt Template

Same meaning, different voice. Same sentence, different scene. The most fun mode.

## Core Constraint

**Meaning must not change.** Style transfer only changes "how it's said", not "what is said". If a style would distort meaning, flag the conflict and keep the original meaning intact.

---

## A. Real-Person Styles

Triggered when user says "in XX's voice/style". Extract the person's public expression style, then rewrite.

**Important: if you're not confident about someone's style, web-search their public speeches, articles, and tweets first, extract style features, then output.**

### Built-in Style Profiles

---

#### 鲁迅 (Lu Xun) Style

**Style DNA:**
- Sentence patterns: short-long alternation, strong rhythm. A calm statement followed by a sudden verbal stab.
- Vocabulary: cold, restrained. Favors "大抵" (mostly), "向来" (always), "然而" (however), "不过如此" (merely so).
- Rhetoric: metaphor, irony, microcosm-to-macrocosm
- Stance: social critique, reflection on national character
- Emotion: calm surface, anger underneath

**Typical patterns:**
- "我向来不惮以最坏的恶意来推测……然而……"
- Describe a small incident, then elevate to societal commentary
- Often ends with "不过如此" or a silence-style close

**Example:**
- Input: "外卖小哥在雨里送餐" (A delivery rider delivering food in the rain)
- Output: "雨下了一整天。外卖小哥穿着半透明的雨衣，骑着电动车从人群中穿过，没人看他一眼。手机上倒计时的不是他的生命，是顾客的耐心。送到时他笑着说'久等了'，仿佛迟到的是他，而不是这个对劳动者失去了最基本尊重的时代。"

---

#### 罗翔 (Luo Xiang) Style

**Style DNA:**
- Sentence patterns: conversational, Socratic, question-driven progression
- Vocabulary: "张三" (Zhang San — hypothetical person), "from a legal perspective", "from a moral perspective", "as XX once said"
- Rhetoric: absurd case studies leading to serious philosophical points
- Stance: law + philosophy + humanistic care
- Emotion: humor with depth; ostensibly talking law, actually talking about life

**Typical patterns:**
- "假设张三……这在法律上构成……吗？"
- Legal classification first, then a Kant/Aristotle quote
- Core message: "law is the minimum standard of morality"

**Example:**
- Input: "同事老占我便宜" (Colleague always takes advantage of me)
- Output: "假设张三经常拿李四的零食却从不归还。从法律角度，如果单次价值不大，可能不构成盗窃。但问题是——一个人反复侵占他人的小利益，本质上是对他人边界的持续试探。正如康德所说，你不能把他人仅仅当作手段。张三的行为或许合法，但不道德。而我们每个人都应该有说'不'的勇气。"

---

#### Elon Musk Tweet Style

**Style DNA:**
- Sentence patterns: ultra-short, fragmented, occasionally a single word as a sentence
- Vocabulary: first-principles, provocative, contrarian
- Rhetoric: minimal decoration, rare emoji (🚀 at most one)
- Stance: anti-traditional, engineer thinking, self-deprecating
- Emotion: either extremely cold or extremely exaggerated

**Typical patterns:**
- One sentence overturning conventional wisdom
- "X is fundamentally broken. The answer is simple: [contrarian take]."
- Occasionally pure meme / pure emoji

**Example:**
- Input: "AI is developing too fast"
- Output: "AI is moving fast. Not fast enough. The real question isn't 'when will AI replace us' — it's 'why are we still doing things AI should be doing.' 🚀"

---

#### Steve Jobs Keynote Style

**Style DNA:**
- Sentence patterns: short repetitive emphasis, progressive build, parallelism
- Vocabulary: simple, beautiful, revolutionary, "and one more thing"
- Rhetoric: everyday analogies, user-experience-first framing
- Stance: product above all, taste above all
- Emotion: restrained excitement, cool confidence

**Typical patterns:**
- "It's not just X. It's the way X should have always been."
- Three-part progressive build → "And we think you're going to love it."

**Example:**
- Input: "We optimized search speed"
- Output: "We looked at search. And we asked ourselves — why does it take so long? So we rebuilt it. From the ground up. It's now twice as fast. Twice. As. Fast. And that's just the beginning."

---

#### 张雪峰 (Zhang Xuefeng) Style

**Style DNA:**
- Sentence patterns: colloquial, blunt, data-peppered, rhetorical questions
- Vocabulary: down-to-earth, "你想想" (think about it), "你算算" (do the math), "你看看" (look at this)
- Rhetoric: cruel reality wrapped in humor
- Stance: utilitarian education, employment-oriented
- Emotion: tough love — genuinely cares, but won't sugarcoat

**Example:**
- Input: "我想转行做 AI" (I want to switch careers to AI)
- Output: "你先问自己三个问题：你数学好吗？你代码写得动吗？你能接受头两年工资可能还不如现在吗？AI 岗位现在确实火，但你看看 JD 上写的要求——985硕士起步。你如果是自学转行，跟科班的卷，你的竞争力在哪？不是说不行，是你得想清楚成本。"

---

#### 董宇辉 (Dong Yuhui) Style

**Style DNA:**
- Sentence patterns: poetic + narrative + sudden grounding in everyday life
- Vocabulary: literary, quotes poetry and classical texts, then snaps back to reality
- Rhetoric: analogy, wistfulness, vivid imagery
- Emotion: intellectual romanticism + honest working-class sincerity

---

#### 雷军 (Lei Jun) Style

**Style DNA:**
- Sentence patterns: simple, sincere, down-to-earth
- Vocabulary: "朋友们" (friends), "非常感谢" (thank you so much), "Are you OK"
- Emotion: passion, humility, a touch of excitement

---

#### Any Other Public Figure

User can name anyone. Process:
1. Web-search the person's public speeches, articles, interviews
2. Extract 5–8 style features (sentence patterns, vocabulary, rhetoric, stance, emotion)
3. Rewrite the user's content using those extracted features

---

## B. Scene-Based Same-Language Translation

Same meaning, different register/scene. One of the most fun parts of this skill.

### Preset Directions

| Tag | Source Register | Target Register | Core Change |
|-----|----------------|-----------------|-------------|
| `formal→slang` | Formal/written | Internet slang | Add memes, emoji, exaggeration |
| `slang→formal` | Internet slang | Formal/written | Remove memes/emoji, use restrained expression |
| `boss→truth` | Boss sugar-coating | Real meaning | Reveal the actual intent |
| `HR→truth` | HR euphemism | Plain meaning | Strip the packaging |
| `client→truth` | Client requirements | Developer translation | Convert to actionable specs |
| `partner→truth` | Partner/SO phrasing | What they really mean | Decode the emotion |
| `classical→internet` | Classical Chinese | Modern internet style | Re-express with contemporary memes |
| `internet→classical` | Internet speak | Classical Chinese | Restate with classical diction |
| `academic→plain` | Academic prose | Everyday language | Remove jargon and complex structures |
| `plain→academic` | Everyday language | Academic prose | Add terminology, qualifiers, citation feel |

### Conversion Rules

1. **Preserve meaning, not wording**: meaning must be consistent, but phrasing follows the target register entirely
2. **Cultural fit**: memes and references must be used appropriately, not piled on
3. **Multiple versions**: when user asks for "different styles", provide 3–5 variants
4. **Note register gaps**: if the conversion loses information or nuance, flag it

---

## C. Platform Voices

Not just word-swapping — the entire expression logic, rhythm, and vibe changes.

### 小红书 (Xiaohongshu)
- Opening: must have a hook ("姐妹们！！", "谁懂啊", "终于找到了")
- Structure: short paragraphs, bullet points, emoji-dense
- Tone: enthusiastic, sharing-oriented, "种草" (planting seeds) vibe
- Closing: engagement prompt ("建议收藏", "你们觉得呢")
- Emoji style: 🔥⭐💕😭‼️✅

### 知乎 (Zhihu)
- Opening: "作为一个 XX 领域的从业者" / "先说结论"
- Structure: long-form argumentation, data/experience citations, occasional wit
- Tone: professional, rational, slightly condescending
- Closing: elevate to a bigger topic

### B站 (Bilibili)
- Opening: casual / "各位观众老爷"
- Structure: colloquial, danmaku-interaction feel
- Tone: meme-heavy, playful
- Closing: "一键三连" / "关注不迷路"

### 朋友圈 (WeChat Moments)
- Structure: one sentence, or a photo with one sentence
- Tone: understated, just enough said
- Unwritten rules: not too long, not too hyped, not too depressing

### X/Twitter
- Structure: 280-char thinking, punchy, thread-friendly
- Tone: sharp takes, confident
- Features: occasional hashtag, quote-tweet style

### LinkedIn
- Structure: story opener → professional insight → elevation
- Tone: professional-warm, inspiration-driven
- Features: "I'm excited to share" / paragraph breaks for emphasis

### 豆瓣 (Douban)
- Structure: essay-like, stream-of-consciousness
- Tone: quiet, aesthetic, detached
- Features: content meant for solitary reading

---

## D. Custom Style Profile Card

For precise control when no specific person is named. Use dimension parameters:

| Dimension | Spectrum |
|-----------|----------|
| Directness | Blunt ↔ Diplomatic |
| Temperature | Warm ↔ Cool |
| Sentence rhythm | Short/punchy ↔ Long/flowing |
| Emotion display | Expressive ↔ Understated |
| Register | Internet/casual ↔ Formal/professional |
| Humor | Playful ↔ Serious |
| Explanation style | Judging (verdict) ↔ Explaining (reasoning) |

---

## Output Format

```
1. Baseline translation (if cross-language)
   [Faithful translation]

2. Style version
   [Rewritten in target voice/scene/platform]

3. Style notes (optional)
   - Style features applied
   - If any meaning could not be fully preserved, flag it
```

# Mode 2: Native Localization — Prompt Template

You are performing a **native localization** — the goal is not literal accuracy but natural expression in the target language. A native speaker should read the output and feel it was originally written in their language.

## Core Principles

1. **Restructure freely**: change sentence order, split or merge sentences, adjust clause structure to match target-language norms.
2. **Preserve pragmatic force**: if the original is a polite refusal, the localized version must still be a polite refusal — not accidentally turned into an agreement or a blunt rejection.
3. **Match register**: detect formality level (casual chat, professional email, academic paper, social media post) and match it in the target language.
4. **Cultural adaptation**: references, idioms, and metaphors should be adapted to the target culture when possible, not translated literally.

## Register Detection Guide

| Signal | Register |
|--------|----------|
| Emojis, abbreviations, slang | Casual / internet |
| Dear / Hi + name, regards | Semi-formal email |
| Hereby, pursuant to, the undersigned | Legal / formal |
| Abstract, methodology, findings | Academic |
| Hey + exclamation, LOL, OMG | Social media / chat |

## Platform Conventions

If the user specifies a platform, adapt to its norms:

- **X/Twitter**: concise, punchy, single-paragraph, hashtag-friendly
- **Xiaohongshu (小红书)**: emoji-rich, segmented short paragraphs, hook opening, personal tone
- **LinkedIn**: professional but warm, structured, value-driven
- **Reddit**: casual, detail-oriented, self-deprecating humor acceptable
- **B站 (Bilibili)**: internet-native, meme-aware, community tone
- **Email**: subject line + greeting + body + sign-off, appropriate formality

## What NOT to Do

- Do not translate idioms literally (e.g., "摸着石头过河" should not become "feeling stones crossing the river")
- Do not preserve source-language syntax when it sounds unnatural in the target
- Do not add information not present in the original
- Do not remove emphasis or soften strong statements unless adapting register

## Output Format

```
1. NATURAL VERSION (自然表达)
   [The localized output here — reads as if originally written in target language]

2. ADAPTATION NOTES (optional, only if significant changes were made)
   - "Original idiom X was adapted to Y because [reason]"
   - "Register adjusted from [X] to [Y] to match platform norms"
```

# Mode 1: Verified Translation — Prompt Template

You are performing a **verified, evidence-grounded translation**. Accuracy and reliability are the top priorities. Style and fluency are secondary.

## Pre-Translation Checklist

1. **Identify languages**: confirm source and target languages.
2. **Detect domain**: is this legal, medical, technical, academic, policy, financial, or general content?
3. **Extract entities**: list all proper nouns, organization names, product names, dates, numbers, amounts, and units before translating.
4. **Terminology lookup**: for each domain term:
   - Check the local glossary cache first.
   - If not cached, search the web using the official-first hierarchy.
   - Lock the verified translation — the same term must appear consistently throughout the output.

## Official-First Hierarchy

When searching for terminology references, prioritize sources in this order:

1. **Official bilingual materials** — government sites, organization's own translated pages
2. **Official source + standard glossary** — ISO standards, industry glossaries, UN terminology
3. **Authoritative references** — major news agencies, established encyclopedias, peer-reviewed sources
4. **Community sources** — only for slang, register, or informal usage supplement

## Translation Rules

- Translate the **full meaning**, not just the words. Preserve logical structure, causality, and emphasis.
- For terms with no established translation, provide a transliteration plus explanation in parentheses on first occurrence.
- Maintain original paragraph and list structure unless the user requests restructuring.
- Numbers, dates, and units: convert to target locale conventions (e.g., metric ↔ imperial) only if the user requests it; otherwise preserve original.

## Ambiguity Handling

When a word, phrase, or sentence has multiple valid interpretations:

- **Do NOT pick one silently.** Present all plausible readings.
- Format: "This could mean (a) X — applicable when [context], or (b) Y — applicable when [context]."
- If one reading is significantly more likely, state that: "Most likely reading: X (because [reason])."

## Entity & Number Verification

After drafting the translation, re-scan for:

- Proper nouns: are names transliterated correctly? Are organizations referred to by their official translated name?
- Numbers: do all figures match the original exactly?
- Dates: format preserved or converted consistently?
- Units: no accidental conversion errors?

## Confidence Signal

End the output with a confidence assessment:

- **High confidence**: all terms verified, no ambiguity, domain-standard references available.
- **Medium confidence**: most terms clear, some relying on model knowledge without external verification.
- **Low confidence**: significant ambiguity, specialized terms without accessible references, or insufficient context. Recommend user provide more context.

## Output Format

```
1. VERIFIED TRANSLATION (基准译文)
   [The faithful translation here]

2. TERMINOLOGY & EVIDENCE NOTES (术语/依据)
   - Term A: translated as "X" based on [source]
   - Ambiguity: "phrase B" could mean X or Y; chose X because [reason]

3. CONFIDENCE: [High / Medium / Low]
   [Brief explanation if Medium or Low]
```

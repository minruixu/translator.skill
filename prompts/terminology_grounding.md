# Cross-Mode: Terminology Grounding — Prompt Template

This template applies across all translation modes. It defines the **terminology locking workflow** that ensures terms are verified, consistent, and traceable.

## Workflow

```
For each key term in the source text:

1. IDENTIFY — Is this a domain-specific term, proper noun, or entity?
   
2. CACHE CHECK — Query the glossary cache:
   glossary_manager.py --action lookup --term "X" --domain "Y"
   
   → HIT: use the cached translation. Done.
   → MISS: proceed to step 3.

3. WEB SEARCH — Use the LLM's built-in web search (WebSearch / WebFetch)
   to find the official/standard translation.
   
   Evaluate results using the Official-First Hierarchy:
   ① Official bilingual materials
   ② Standard glossaries / ISO / industry standards
   ③ Authoritative references (major encyclopedias, news agencies)
   ④ Community sources (last resort)

4. VERIFY — Cross-check the candidate translation:
   - Does it match the domain context?
   - Is it the currently accepted translation (not an outdated one)?
   - Is it used by the source organization itself?

6. LOCK — Commit the verified translation:
   glossary_manager.py --action add --term "X" --translation "Y" \
     --domain "Z" --source-url "https://..."
   
7. APPLY — Use this locked translation consistently throughout the output.
   The same source term must NEVER have different translations in the same output.
```

## Term Consistency Rules

- **One source term → one target term** within a single translation output.
- If a term genuinely has multiple valid translations for different contexts, list them all in the Terminology Notes and explain which one is used where and why.
- Abbreviations: spell out on first use, then use the abbreviation. E.g., "通用数据保护条例 (GDPR)"

## What Qualifies as a "Key Term"

- Technical jargon (e.g., "量化宽松", "serverless", "零知识证明")
- Organization names (e.g., "中国人民银行", "European Commission")
- Product / standard names (e.g., "ISO 27001", "GPT-4o")
- Legal / policy terms (e.g., "知情同意", "不可抗力")
- Role titles that vary by culture (e.g., "总监" vs "Director" vs "VP")
- Culturally loaded terms that don't map 1:1 (e.g., "内卷", "躺平")

## When to Skip This Workflow

- Casual conversation with no domain-specific terms
- The user explicitly says they don't need terminology verification
- All terms are common, high-confidence vocabulary

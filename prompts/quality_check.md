# Cross-Mode: Quality Check — Prompt Template

This template defines the post-translation quality assurance checks that apply across all modes.

## Checklist

Run these checks after generating the translation output, before presenting to the user.

### 1. Entity Verification

Scan the output for every proper noun, number, date, and unit:

| Check | Pass criteria |
|-------|--------------|
| Person names | Transliteration matches established conventions |
| Organization names | Uses the org's own official translated name |
| Place names | Uses standard geographic name translation |
| Numbers | Exact match with source (no rounding, no conversion unless requested) |
| Dates | Format consistent, values correct |
| Currency | Symbol correct, amount unchanged |
| Units | No accidental metric ↔ imperial conversion |
| URLs / codes | Preserved verbatim, never translated |

### 2. Terminology Consistency

- Every domain term that was locked in the terminology grounding step must appear identically each time it occurs in the output.
- If a term appears differently, correct it before outputting.

### 3. Meaning Preservation

Compare source and output:
- Is any information **added** that wasn't in the original? → Remove it.
- Is any information **omitted** from the original? → Add it back.
- Is any causal/logical relationship **reversed** or **softened**? → Correct it.
- Is any emphasis or hedging **changed**? → Restore the original tone.

Exception: Mode 2 (Native Localization) and Mode 4 (Voice Transfer) allow restructuring, but the **propositional content** must remain identical.

### 4. Ambiguity Handling

- If the source had genuine ambiguity, does the output preserve it or present multiple readings?
- If you chose one interpretation, is the choice justified and labeled?
- Is there any place where the translation introduced ambiguity not present in the original?

### 5. Fact vs. Inference Separation

- Are all factual statements presented as facts?
- Are all interpretive statements (subtext, tone, intent) clearly marked as interpretive?
- Is there any place where a probabilistic judgment is stated as certain?

### 6. Confidence Assessment

Based on all checks above, assign confidence:

| Level | Criteria |
|-------|----------|
| **High** | All terms verified, no ambiguity, entities checked, domain references available |
| **Medium** | Most terms clear, minor reliance on model knowledge, no critical entities at risk |
| **Low** | Significant ambiguity, specialized terms without references, or insufficient context |

If Medium or Low, include a brief explanation of what would raise confidence (e.g., "Confidence would be High if the official Chinese name of this organization could be verified").

### 7. Output Hygiene

- No leftover template placeholders
- No meta-commentary about the translation process (unless the user asked for it)
- Appropriate use of the layered output structure (don't force all 5 layers on simple requests)
- Source text is not accidentally included in the output unless quoting

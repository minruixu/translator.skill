# Installation Guide

## Quick Start

### Claude Code

```bash
# Install to current project (run at git repo root)
mkdir -p .claude/skills
git clone https://github.com/YOUR_USERNAME/verified-translator .claude/skills/verified-translator

# Or install globally
git clone https://github.com/YOUR_USERNAME/verified-translator ~/.claude/skills/verified-translator
```

### OpenClaw

```bash
git clone https://github.com/YOUR_USERNAME/verified-translator ~/.openclaw/workspace/skills/verified-translator
```

## Dependencies

**None required.** The Skill works out of the box.

- Translation and style transfer are handled entirely by the LLM + SKILL.md prompts
- Terminology verification uses the LLM's built-in web search capability
- Glossary cache and translation history use pure JSON (no external libraries)

## Verification

After installation:

```
# In Claude Code:
/translate

# Try it:
用鲁迅的口吻说：今天天气不错
```

## Upgrading

```bash
cd .claude/skills/verified-translator
git pull origin main
```

The `cache/` directory is gitignored — your glossary and history are preserved across upgrades.

## Troubleshooting

**"Skill not found"**: Make sure you cloned into `.claude/skills/` at the git repo root.

**Web search not working**: The Skill relies on the LLM's built-in web search. Make sure your LLM environment supports web search (WebSearch / WebFetch tools).

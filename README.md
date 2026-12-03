# Brand Scene Generator (`brand-scene-generator`)

An open, portable **Agent Skill** that transforms any English brand brief into a strategy-backed **Scene List**, an anti-monotony **Visual Storytelling Highlight** audit, and a scraped **Pinterest Moodboard (`scene-list-board.html`)** mapped across the **A → Z Brand Journey**.

---

## Repository Structure

```text
brand-scene-generator/
├── SKILL.md                              # Core 6-step agent instructions & guardrails
├── README.md                             # Installation & usage guide across AI agents
├── references/
│   ├── visual-highlights-matrix.md       # 8 Visual Storytelling Highlights & overuse caps
│   └── few-shot-datasets.md              # Benchmark datasets (Airbnb & Sendit)
└── scripts/
    ├── scrape_moodboard.py               # Zero-auth Pinterest scraper (HTTP 200 validated)
    └── render_board.py                   # Slide-ready A -> Z HTML Scene List Board builder
```

---

## What the Skill Produces

Given a brand brief (*Brand, Industry, Slogan, One-Liner, Target Audience, Consider List*), the agent strictly executes 6 steps:
1. **Pillar Extraction & Hero Prioritization** — Separates *Actor (Who)* vs. *Value/Product (What)* nouns and designates the core revenue/tech **Hero Pillar**.
2. **Brand Journey (A → Z) & POV Allocation** — Distributes visual focus proportionally (e.g., 80% Origin / 15% Enabler / 5% End User).
3. **Audience & Visual Direction Cross-Check** — Locks casting, lifestyle, cultural cues, and photography tone.
4. **Raw Brand Activation Scenes** — Maps every scene explicitly to a concrete phrase from the brief.
5. **Final Curated Scene List** — Balances scenes across the **8 Visual Storytelling Highlights** (max 40% per category).
6. **Pinterest Scraping & Visual Board** — Fetches real `i.pinimg.com` references via `scripts/scrape_moodboard.py` and renders `scene-list-board.html` via `scripts/render_board.py`.

---

## Installation Across AI Agents

### 1. OpenAI Codex CLI
Clone the repository into your global or project skills folder:
```bash
git clone https://github.com/<your-username>/brand-scene-generator.git ~/.codex/skills/brand-scene-generator
```
Codex automatically detects `SKILL.md`. Trigger it in any session with:
> *"Use the brand-scene-generator skill on this brand brief: ..."*

### 2. ChatGPT (Projects or Custom GPTs)
- **ChatGPT Projects:** Create a new Project, upload `SKILL.md`, `references/visual-highlights-matrix.md`, `references/few-shot-datasets.md`, and both Python scripts into **Project Files**. Add this one-line Project Instruction:
  > *"Always follow the exact 6-step workflow in SKILL.md whenever the user provides a brand brief. Use Code Interpreter to run `render_board.py`."*
- **Custom GPT:** Paste `SKILL.md` into **Instructions**, upload the `references/` and `scripts/` files under **Knowledge**, and enable **Web Search** + **Code Interpreter**.

### 3. Claude Code
```bash
git clone https://github.com/<your-username>/brand-scene-generator.git ~/.claude/skills/brand-scene-generator
```
Or place it inside `.claude/skills/brand-scene-generator` within a specific project.

### 4. Cursor
Clone into your workspace's skills/rules directory:
```bash
git clone https://github.com/<your-username>/brand-scene-generator.git .cursor/skills/brand-scene-generator
```
Reference `@SKILL.md` in Composer/Agent mode when pasting a client brief.

### 5. Gemini CLI
```bash
git clone https://github.com/<your-username>/brand-scene-generator.git ~/.gemini/skills/brand-scene-generator
```

---

## Standalone CLI Usage (Python 3 — Zero External Dependencies)

Both scripts use Python's standard library only (no `pip install` required).

```bash
# 1. Scrape & HTTP-200 validate Pinterest visual references
python3 scripts/scrape_moodboard.py \
  --input scenes_keywords.json \
  --output scraped_moodboard.json \
  --per-query 2

# 2. Render the A -> Z presentation-ready HTML board
python3 scripts/render_board.py \
  --input scraped_moodboard.json \
  --output scene-list-board.html
```

Open `scene-list-board.html` in any browser and print/save as PDF (landscape) for client decks.

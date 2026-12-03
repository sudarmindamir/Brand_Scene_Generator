#!/usr/bin/env python3
"""
Slide-Ready HTML Scene List Board Renderer for brand-scene-generator.

Transforms scraped_moodboard.json into a clean, presentation-ready HTML board
following the Brand Journeys (A -> Z) layout with yellow Imagery Storytelling
pills, green Activated Value pills, vertical visualize|moodboarding arrows,
and validated Pinterest photo grids.

Usage:
    python3 scripts/render_board.py \
        --input scraped_moodboard.json \
        --output scene-list-board.html
"""

import argparse
import html
import json


def esc(text: str) -> str:
    return html.escape(str(text or ""))


def render_html(data: dict) -> str:
    brand = esc(data.get("brand", "Brand"))
    subtitle = esc(
        data.get(
            "subtitle",
            'BY "BRAND JOURNEYS" PRODUCT/SERVICE → [AND BETWEEN] → END USER',
        )
    )
    columns = data.get("columns", [])
    col_count = max(len(columns), 1)

    timeline_dots = "".join(
        f'<div class="timeline-node"><span class="dot"></span></div>'
        for _ in columns
    )

    columns_html = []
    for col in columns:
        stage = esc(col.get("stage", "STAGE"))
        pov = esc(col.get("pov_weight", ""))
        pov_badge = f'<span class="pov-tag">{pov}</span>' if pov else ""

        scenes_items = []
        for idx, sc in enumerate(col.get("scenes", []), start=1):
            desc = esc(sc.get("description", sc.get("title", "")))
            hl = esc(sc.get("highlight", ""))
            val = esc(sc.get("activated_value", ""))
            hl_pill = f'<span class="pill pill-yellow">{hl}</span>' if hl else ""
            val_pill = f'<span class="pill pill-green">{val}</span>' if val else ""
            scenes_items.append(
                f"""
                <li class="scene-item">
                    <span class="scene-num">{idx}.</span>
                    <div class="scene-body">
                        <span class="scene-text">{desc}</span>
                        <div class="pills">{hl_pill}{val_pill}</div>
                    </div>
                </li>
                """
            )

        photos = col.get("moodboard_images", [])
        if photos:
            photo_cards = []
            for p in photos[:4]:
                img_url = esc(p.get("image_url", ""))
                src_url = esc(p.get("source_url", img_url))
                cap = esc(p.get("caption", "Reference"))
                photo_cards.append(
                    f"""
                    <a class="photo-card" href="{src_url}" target="_blank" rel="noopener noreferrer" title="{cap}">
                        <img src="{img_url}" alt="{cap}" loading="lazy" />
                    </a>
                    """
                )
            grid_html = f'<div class="photo-grid">{"".join(photo_cards)}</div>'
        else:
            grid_html = '<div class="empty-grid">Run scrape_moodboard.py to populate visual references</div>'

        columns_html.append(
            f"""
            <section class="journey-col">
                <header class="col-header">
                    <h2>{stage}</h2>
                    {pov_badge}
                </header>
                <ol class="scene-list">
                    {"".join(scenes_items)}
                </ol>
                <div class="arrow-bridge">
                    <span class="arrow-label left">visualize</span>
                    <div class="arrow-line"></div>
                    <span class="arrow-label right">moodboarding</span>
                </div>
                {grid_html}
            </section>
            """
        )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>{brand} — Scene List Board</title>
<style>
  :root {{
    --bg: #ffffff;
    --ink: #111111;
    --muted: #555555;
    --line: #d8d8d8;
    --pill-yellow: #f0e632;
    --pill-green: #22c55e;
  }}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    font-family: -apple-system, BlinkMacSystemFont, "Inter", "Helvetica Neue", Arial, sans-serif;
    background: #f5f5f5;
    color: var(--ink);
    padding: 32px;
  }}
  .board {{
    max-width: 1440px;
    margin: 0 auto;
    background: var(--bg);
    padding: 48px 44px 56px;
    border-radius: 12px;
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.06);
  }}
  .board-header {{
    text-align: center;
    margin-bottom: 36px;
  }}
  .brand-kicker {{
    font-size: 12px;
    letter-spacing: 0.16em;
    text-transform: uppercase;
    color: var(--muted);
    margin-bottom: 6px;
  }}
  .board-header h1 {{
    font-size: 56px;
    font-weight: 500;
    letter-spacing: 0.04em;
    line-height: 1.05;
    margin-bottom: 10px;
  }}
  .subtitle {{
    font-size: 13px;
    letter-spacing: 0.06em;
    color: var(--ink);
    margin-bottom: 14px;
  }}
  .legend {{
    display: inline-flex;
    gap: 10px;
    align-items: center;
  }}
  .pill {{
    display: inline-block;
    padding: 3px 10px;
    border-radius: 999px;
    font-size: 11px;
    font-weight: 600;
    line-height: 1.3;
  }}
  .pill-yellow {{ background: var(--pill-yellow); color: #1a1a1a; }}
  .pill-green {{ background: var(--pill-green); color: #052e16; }}

  /* A -> Z Timeline */
  .timeline-wrap {{
    position: relative;
    margin: 28px 0 24px;
    padding: 18px 0 8px;
  }}
  .timeline-ends {{
    display: flex;
    justify-content: space-between;
    font-size: 15px;
    font-weight: 600;
    margin-bottom: 8px;
  }}
  .timeline-axis {{
    position: relative;
    height: 2px;
    background: var(--ink);
    display: grid;
    grid-template-columns: repeat({col_count}, 1fr);
    align-items: center;
  }}
  .timeline-axis::after {{
    content: "";
    position: absolute;
    right: -1px;
    top: -4px;
    width: 8px;
    height: 8px;
    border-top: 2px solid var(--ink);
    border-right: 2px solid var(--ink);
    transform: rotate(45deg);
  }}
  .timeline-node {{
    display: flex;
    justify-content: center;
  }}
  .dot {{
    width: 11px;
    height: 11px;
    background: var(--ink);
    border-radius: 50%;
  }}

  /* Columns */
  .columns-grid {{
    display: grid;
    grid-template-columns: repeat({col_count}, 1fr);
    gap: 0;
  }}
  .journey-col {{
    padding: 12px 24px 0;
    border-right: 1px dashed var(--line);
    display: flex;
    flex-direction: column;
  }}
  .journey-col:last-child {{ border-right: none; }}
  .col-header {{
    text-align: center;
    margin-bottom: 24px;
  }}
  .col-header h2 {{
    font-size: 18px;
    font-weight: 600;
    letter-spacing: 0.06em;
    text-transform: uppercase;
  }}
  .pov-tag {{
    display: inline-block;
    margin-top: 4px;
    font-size: 11px;
    color: var(--muted);
  }}
  .scene-list {{
    list-style: none;
    display: flex;
    flex-direction: column;
    gap: 14px;
    flex-grow: 1;
  }}
  .scene-item {{
    display: flex;
    gap: 8px;
    font-size: 13.5px;
    line-height: 1.45;
  }}
  .scene-num {{
    font-weight: 600;
    color: var(--ink);
    min-width: 18px;
  }}
  .pills {{
    display: flex;
    flex-wrap: wrap;
    gap: 6px;
    margin-top: 5px;
  }}

  /* Visualize | Moodboarding Arrow */
  .arrow-bridge {{
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 12px;
    margin: 28px 0 22px;
  }}
  .arrow-label {{
    font-size: 11px;
    color: var(--muted);
    letter-spacing: 0.02em;
  }}
  .arrow-line {{
    position: relative;
    width: 1.5px;
    height: 54px;
    background: var(--ink);
  }}
  .arrow-line::after {{
    content: "";
    position: absolute;
    bottom: 0;
    left: -3.5px;
    width: 7px;
    height: 7px;
    border-right: 1.5px solid var(--ink);
    border-bottom: 1.5px solid var(--ink);
    transform: rotate(45deg);
  }}

  /* Photo Grid */
  .photo-grid {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(110px, 1fr));
    gap: 8px;
  }}
  .photo-card {{
    display: block;
    aspect-ratio: 4 / 3;
    overflow: hidden;
    border-radius: 4px;
    background: #eeeeee;
  }}
  .photo-card img {{
    width: 100%;
    height: 100%;
    object-fit: cover;
    display: block;
    transition: transform 0.25s ease;
  }}
  .photo-card:hover img {{
    transform: scale(1.04);
  }}
  .empty-grid {{
    border: 1px dashed var(--line);
    border-radius: 6px;
    padding: 20px;
    text-align: center;
    font-size: 12px;
    color: var(--muted);
  }}

  @media print {{
    body {{ background: #ffffff; padding: 0; }}
    .board {{ box-shadow: none; padding: 24px; }}
  }}
</style>
</head>
<body>
  <main class="board">
    <header class="board-header">
      <div class="brand-kicker">{brand}</div>
      <h1>SCENE LIST</h1>
      <div class="subtitle">{subtitle}</div>
      <div class="legend">
        <span class="pill pill-yellow">Imagery storytelling</span>
        <span class="pill pill-green">Activate "Value"</span>
      </div>
    </header>

    <div class="timeline-wrap">
      <div class="timeline-ends">
        <span>A</span>
        <span>Z</span>
      </div>
      <div class="timeline-axis">
        {timeline_dots}
      </div>
    </div>

    <div class="columns-grid">
      {"".join(columns_html)}
    </div>
  </main>
</body>
</html>
"""


def main() -> None:
    parser = argparse.ArgumentParser(description="Render an A -> Z Brand Journey Scene List HTML board.")
    parser.add_argument("--input", required=True, help="Path to scraped_moodboard.json")
    parser.add_argument("--output", required=True, help="Path to output scene-list-board.html")
    args = parser.parse_args()

    with open(args.input, "r", encoding="utf-8") as f:
        data = json.load(f)

    html_content = render_html(data)
    with open(args.output, "w", encoding="utf-8") as f:
        f.write(html_content)

    print(f"[Done] Rendered Scene List Board -> {args.output}")


if __name__ == "__main__":
    main()

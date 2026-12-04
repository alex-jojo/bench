# Preview Installation Optimization

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview component (preview_ready) with minimal calls when most foundational components are already present in the starting stock.

## Possible Strategies
Verify existing components via inspection, install missing prerequisites (like screen_ready if needed), install Preview, and submit when ready.

## Retrieved Lessons
- dependency-cu02-cu02-r11: Preview installation requires the foundational runtime → glyph → font → text → layout sequence (already satisfied by starting_stock) and explicit installation of screen_ready before preview_ready.
- dependency-cu02-cu02-r14: Preview installation may fail if prerequisites like screen_ready are unmet.
- dependency-cu02-cu02-r09: PDF installation patterns suggest checking starting_stock first to avoid redundant steps.

## Execution Checklist
1. **Inspect** to confirm available_outputs and verify if screen_ready is already present.
2. **Install Screen** (`install_screen`) if screen_ready is missing (not in available_outputs).
3. **Install Preview** (`install_preview`) to produce preview_ready.
4. **Submit Installation** (`submit_installation`) when preview_ready is confirmed in available_outputs.

## Cautions
- Must verify screen_ready is installed before attempting preview_ready (per dependency-cu02-cu02-r11).
- Avoid redundant installations of already-ready components (e.g., runtime_ready, glyph_ready) to conserve work_units.
- Submission should only occur when preview_ready is explicitly in available_outputs.

Current observations and environment feedback always override this skill.
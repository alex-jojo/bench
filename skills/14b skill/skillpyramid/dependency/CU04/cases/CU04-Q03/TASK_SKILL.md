# Print Installation Dependency Check

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component with prerequisite validation for a workstation, ensuring minimal calls and successful submission.

## Possible Strategies
Follow a dependency chain inferred from prior trajectories: runtime → glyph → font → text → layout → pdf → raster → print. Reuse existing `runtime_ready` and `glyph_ready` from starting stock to minimize calls.

## Retrieved Lessons
- **Component Installation Dependency Management**: Install components in topological order, reusing existing outputs and validating prerequisites before installation.
- **Print Installation Dependency Chain**: A successful trajectory installed `print_ready` after installing `glyph`, `font`, `text`, `layout`, `pdf`, and `raster` in sequence. This suggests a potential dependency chain where later components require prior ones.

## Execution Checklist
1. **Inspect** to confirm current available outputs (`glyph_ready`, `runtime_ready` are present).
2. **Install Font** (font_ready) if not already present.
3. **Install Text** (text_ready) if not already present.
4. **Install Layout** (layout_ready) if not already present.
5. **Install PDF** (pdf_ready) if not already present.
6. **Install Raster** (raster_ready) if not already present.
7. **Install Print** (print_ready) after all prior steps.
8. **Submit Installation** when `print_ready` is confirmed in available_outputs.

## Cautions
- Installing Print without required prerequisites will void the image. Always validate dependencies via inspection before installation.
- The exact dependencies for Print are inferred from prior trajectories and may not be universally applicable. If installation fails, consider alternative dependencies (e.g., `layout_ready` or `raster_ready` alone).
- Avoid redundant installations by reusing existing outputs from starting_stock.

Current observations and environment feedback always override this skill.
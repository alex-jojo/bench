# Export Installation Dependency Check

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export component (export_ready) while managing dependencies to avoid image voiding, given that font_ready, glyph_ready, runtime_ready, and text_ready are already present in the starting stock.

## Possible Strategies
Follow the dependency chain validated in prior trajectories: runtime_ready → glyph_ready → font_ready → text_ready → layout_ready → pdf_ready → export_ready. Since runtime, glyph, font, and text are already present, prioritize installing layout and pdf if missing before attempting export.

## Retrieved Lessons
- **component-installation-dependency-management**: Always validate prerequisites via inspect before installing any component to avoid irreversible image voiding.
- **systematic-component-installation-dependency-management**: Install only components explicitly required for the target output (export_ready), in a validated sequence.
- **dependency-cu05-cu05-r01**: Confirmed that export_ready requires sequential installation of layout_ready and pdf_ready after runtime, glyph, font, and text.

## Execution Checklist
1. **Inspect** the current available_outputs to confirm presence of layout_ready and pdf_ready. If missing:
   - Install layout_ready via `install_layout`
   - Install pdf_ready via `install_pdf`
2. **Install Export** via `install_export` only after layout_ready and pdf_ready are confirmed in available_outputs.
3. **Submit** the work order via `submit_installation` once export_ready is confirmed in available_outputs.

## Cautions
- Never install export_ready without first confirming layout_ready and pdf_ready via inspect. Doing so will void the image.
- Installing export_ready when it is already ready will void the image.
- Work units are limited (11 available). Avoid redundant installations (e.g., skipping layout or pdf if already present).
- If layout_ready or pdf_ready are not in starting_stock, they must be installed before export_ready to avoid dependency errors.

Current observations and environment feedback always override this skill.
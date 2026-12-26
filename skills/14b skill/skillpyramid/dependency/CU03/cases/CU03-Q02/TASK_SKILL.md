# Export Component Installation with Runtime Prerequisites

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Component installation with prerequisites, specifically targeting `export_ready` when `runtime_ready` is already present in the starting stock.

## Possible Strategies
Follow the sequential installation pattern with runtime dependencies, reusing existing outputs and installing only the required component (`export_ready`) once prerequisites are confirmed.

## Retrieved Lessons
- **sequential-component-installation-with-runtime-prerequisites**: Confirms the need to verify prerequisite status before installation and reuse existing outputs.
- **component-installation-prerequisite-sequence**: Highlights the importance of inspecting `available_outputs` and installing components in order.
- **dependency-cu03-cu03-r01**: Indicates that `export_ready` may require prior installation of `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`, and `pdf_ready`, but this task's starting stock already includes `runtime_ready`, `font_ready`, `glyph_ready`, and `text_ready`.

## Execution Checklist
1. **Inspect** the current `available_outputs` to confirm `runtime_ready` is present (already in starting_stock).
2. **Install Export** component using `install_export` since no additional prerequisites are required beyond those already satisfied.
3. **Submit** when `export_ready` is confirmed in `available_outputs`.

## Cautions
- Do not install components with unmet prerequisites (e.g., `layout_ready` or `pdf_ready` if they are not in starting_stock).
- Verify `starting_stock` contents before installation to avoid redundant steps.
- Use minimal calls by installing only the required component (`export_ready`) and submitting immediately upon success.

Current observations and environment feedback always override this skill.
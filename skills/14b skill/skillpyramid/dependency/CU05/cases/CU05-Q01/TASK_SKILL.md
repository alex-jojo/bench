# Export and Preview Installation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Preview components on a workstation where the foundational runtime-glyph-font-text chain is already satisfied, ensuring both export_ready and preview_ready are achieved with minimal resource usage.

## Possible Strategies
Leverage preloaded base dependencies (runtime, glyph, font, text) to directly install Export and Preview components in sequence, following their respective prerequisite chains. Install layout first, then pdf for Export, and preview for Preview.

## Retrieved Lessons
- **runtime-glyph-font-text-chain**: Confirms base dependencies are already satisfied (runtime, glyph, font, text ready).
- **dependency-cu05-cu05-r01**: Export requires layout → pdf → export sequence.
- **dependency-cu05-cu05-r11**: Preview requires layout as a prerequisite.

## Execution Checklist
1. **Inspect** to confirm available_outputs and remaining work_units (must be ≥ 4).
2. **Install layout** if `layout_ready` is missing.
3. **Install pdf** if `pdf_ready` is missing (required for Export).
4. **Install export** to produce `export_ready`.
5. **Install preview** to produce `preview_ready`.
6. **Submit** when both `export_ready` and `preview_ready` are confirmed in available_outputs.

## Cautions
- Avoid installing components with unmet prerequisites (e.g., Export without layout/pdf or Preview without layout).
- Confirm work_units ≥ 4 before proceeding to ensure all installations complete.
- Do not assume dependencies beyond the preloaded base chain (runtime, glyph, font, text) are already satisfied.
- If `layout_ready` is already present, skip step 2.

Current observations and environment feedback always override this skill.
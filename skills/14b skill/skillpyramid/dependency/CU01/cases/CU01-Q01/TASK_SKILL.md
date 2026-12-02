# Export and Preview Installation Plan

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Preview components on a workstation with minimal calls while respecting dependencies and avoiding irreversible failures.

## Possible Strategies
1. Validate dependencies for Export and Preview using available outputs and starting_stock.
2. Install missing prerequisites in the correct order (Layout first, then Export and Preview).
3. Submit only when both required outputs are confirmed ready.

## Retrieved Lessons
- **component-installation-dependency-validation-and-ordering**: Validate dependencies before installation to avoid image voiding.
- **dependency-cu01-cu01-r12**: Preview requires Layout as a prerequisite; installing Preview without Layout will fail irreversibly.

## Execution Checklist
1. **Inspect** available_outputs to confirm starting_stock (font_ready, glyph_ready, runtime_ready, text_ready) and identify missing components (layout_ready, export_ready, preview_ready).
2. **Install layout_ready** first, as it is a prerequisite for both Export and Preview.
3. **Install export_ready** after Layout is ready.
4. **Install preview_ready** after Layout is ready.
5. **Submit** when both export_ready and preview_ready are confirmed in available_outputs.

## Cautions
- Never install Export or Preview without first installing Layout (avoids irreversible failure).
- Reuse existing outputs (font_ready, glyph_ready, runtime_ready, text_ready) to minimize calls.
- Submit immediately after achieving both required outputs to avoid unnecessary installations.

Current observations and environment feedback always override this skill.
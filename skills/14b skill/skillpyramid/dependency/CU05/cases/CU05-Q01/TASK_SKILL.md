# Export and Preview Installation Plan

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Preview components on a workstation with minimal calls while avoiding image voiding by validating dependencies through inspection.

## Possible Strategies
1. Use inspection to identify missing prerequisites for Export and Preview
2. Install required dependencies in sequence (Runtime → Glyph → Font → Text → Layout → PDF for Export)
3. Install Preview directly if no prerequisites are required
4. Submit only when both required outputs are confirmed

## Retrieved Lessons
- From component-installation-dependency-management: Always validate dependencies through inspection before installing components to avoid irreversible image voiding
- From dependency-cu05-cu05-r01: Export requires sequential installation of Runtime, Glyph, Font, Text, Layout, and PDF before it can be installed
- From dependency-cu05-cu05-r14: Direct installation of Print/Preview is possible if no prerequisites are explicitly required

## Execution Checklist
1. **Inspect** to confirm available_outputs contains font_ready, glyph_ready, runtime_ready, text_ready from starting_stock
2. **Install layout** if missing (required prerequisite for Export)
3. **Install pdf** if missing (required prerequisite for Export)
4. **Install export** if missing
5. **Install preview** if missing (no prerequisites explicitly required)
6. **Submit** when both export_ready and preview_ready are confirmed in available_outputs

## Cautions
- Never install Export without first installing Layout and PDF - this will void the image
- Confirm Preview has no hidden prerequisites through inspection before installing
- Submit only when both required outputs are explicitly ready
- Avoid redundant installations of components already present in starting_stock

Current observations and environment feedback always override this skill.
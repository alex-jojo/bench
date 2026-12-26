# Export and Preview Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Preview components on a workstation when font, glyph, runtime, and text are already present in the starting stock

## Possible Strategies
Follow the validated component installation sequence management approach to ensure:
1. Export is installed directly if no prerequisites are missing
2. Preview is installed after verifying its full dependency chain (layout → screen) through sequence validation

## Retrieved Lessons
- From dependency-cu07-cu07-r11: Preview requires a validated sequence of runtime → glyph → font → text → layout → screen → preview
- From component-installation-sequence-management: Must validate prerequisites before installation to avoid image voiding
- From dependency-cu07-cu07-r12: Preview installation may fail if layout_ready is missing, requiring sequence validation

## Execution Checklist
1. [inspect] Confirm current available_outputs contains font_ready, glyph_ready, runtime_ready, text_ready (from starting_stock)
2. [install_export] Install Export component if export_ready is not in available_outputs
3. [install_layout] Install Layout component if layout_ready is not in available_outputs
4. [install_screen] Install Screen component if screen_ready is not in available_outputs
5. [install_preview] Install Preview component if preview_ready is not in available_outputs
6. [submit_installation] Submit when both export_ready and preview_ready are in available_outputs

## Cautions
- Never install components that are already in available_outputs (would void the image)
- Always validate layout_ready and screen_ready prerequisites before installing preview
- Work units must be sufficient for all installation attempts (11 available in this case)
- Submit only when both required outputs (export_ready AND preview_ready) are confirmed

Current observations and environment feedback always override this skill.
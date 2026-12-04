# Export and Preview Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Preview components on a workstation with minimal calls while respecting dependencies

## Possible Strategies
Verify starting_stock components, install missing Export and Preview components in optimal order, then submit when both are ready

## Retrieved Lessons
- prerequisite-dependency-management: Validate installation order to prevent image voiding
- dependency-cu03-cu03-r02: Export installation requires font, glyph, runtime already present
- dependency-cu03-cu03-r16: Preview installation depends on text and runtime readiness

## Execution Checklist
1. Confirm starting_stock contains font_ready, glyph_ready, runtime_ready, text_ready (already present)
2. Use inspect to verify no prior installations of export_ready or preview_ready
3. Install Export component using install_export if not already ready
4. Install Preview component using install_preview if not already ready
5. Submit via submit_installation when both export_ready and preview_ready are confirmed in available_outputs

## Cautions
- Do not install components that are already ready
- Verify prerequisites before installation to avoid voiding the image
- Submit only when both required outputs are explicitly ready
- With no work units left, installation has no effect

Current observations and environment feedback always override this skill.
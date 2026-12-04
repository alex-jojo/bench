# Preview and Print Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components on a workstation image with existing font, glyph, raster, runtime, and screen components ready

## Possible Strategies
1. Use prerequisite validation to confirm no missing dependencies for Preview and Print
2. Install Preview component first, then Print component
3. Submit when both preview_ready and print_ready are confirmed

## Retrieved Lessons
- From Print Installation Dependency Chain: Print requires glyph, font, raster, and runtime which are already present in starting_stock
- From Prerequisite Dependency Management: Always validate dependencies before installation to prevent image voiding

## Execution Checklist
1. Use inspect tool to confirm current available_outputs and remaining resources
2. Install Preview component using install_preview tool if not already present
3. Install Print component using install_print tool if not already present
4. Verify both preview_ready and print_ready are in available_outputs
5. Use submit_installation tool when both required outputs are ready

## Cautions
- Never install components already present in starting_stock
- Ensure sufficient work_units remain for all required installations (currently 11 units available)
- Do not install components with unmet prerequisites (validate through inspect first)
- Submit only when both preview_ready and print_ready are confirmed

Current observations and environment feedback always override this skill.
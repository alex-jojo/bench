# Preview and Print Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components on a workstation with existing font, glyph, and runtime components, following dependency rules to avoid image voiding

## Possible Strategies
1. Use component-installation-sequence-management to validate dependencies
2. Install required prerequisites (layout, screen) before Preview
3. Install Print component directly if no dependencies are required
4. Submit only when both preview_ready and print_ready are confirmed

## Retrieved Lessons
- From dependency-cu07-cu07-r12: Preview requires layout_ready as a prerequisite
- From component-installation-sequence-management: Must validate installation sequence to avoid image voiding
- From dependency-cu07-cu07-r11: Preview depends on runtime → glyph → font → text → layout → screen sequence

## Execution Checklist
1. Inspect available_outputs to confirm starting_stock (font_ready, glyph_ready, runtime_ready)
2. Check if layout_ready is present (not in starting_stock)
3. Check if screen_ready is present (not in starting_stock)
4. Install layout component using install_layout
5. Install screen component using install_screen
6. Install preview component using install_preview
7. Install print component using install_print
8. Inspect available_outputs to confirm preview_ready and print_ready
9. Submit installation using submit_installation

## Cautions
- Installing Preview without layout_ready will void the image
- Installing Print without verifying its dependencies may cause errors
- Each installation consumes 1 work unit and 1 call
- Submit only when both required outputs are explicitly ready
- Cannot reinstall components already in available_outputs

Current observations and environment feedback always override this skill.
# Export and Print Installation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Print components to meet the target output requirements when prerequisites (Text, Layout, etc.) are already available in starting_stock.

## Possible Strategies
1. Verify Export and Print components are not already installed
2. Install Export component to produce export_ready
3. Install Print component to produce print_ready
4. Submit installation when both required outputs are ready

## Retrieved Lessons
- Use the existing text_ready from starting_stock to satisfy prerequisites for Export and Print
- Confirm layout_ready is available from starting_stock for Print installation
- Avoid redundant installations of font/glyph components since they're already present

## Execution Checklist
1. [inspect | checks: available_outputs does not contain export_ready or print_ready]
2. [install_export | requires: export not installed | produces: export_ready]
3. [install_print | requires: print not installed | produces: print_ready]
4. [submit_installation | requires: export_ready AND print_ready in available_outputs]

## Cautions
- Assumes all prerequisite components (text_ready, layout_ready) are already available in starting_stock
- Installing missing components directly is safe due to pre-existing dependencies
- Submission only occurs when both required outputs are confirmed ready
Current observations and environment feedback always override this skill.
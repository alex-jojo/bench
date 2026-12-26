# Export, Preview, and Print Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Component installation for a workstation requiring export_ready, preview_ready, and print_ready outputs

## Possible Strategies
1. Verify preloaded Export is already ready
2. Install missing Preview component following prerequisite sequence (Runtime → Glyph → Font → Text → Screen → Preview)
3. Install missing Print component ensuring all dependencies are satisfied
4. Submit immediately when all three required outputs are confirmed in available_outputs

## Retrieved Lessons
- From "sequential-component-installation-pattern": Always verify prerequisites through inspection before installing components, and reuse existing outputs to minimize resource consumption
- From "dependency-cu09-cu09-r08": Submit immediately when required outputs are ready to avoid unnecessary installations that may introduce dependencies or waste resources

## Execution Checklist
1. **Inspect** to confirm current available_outputs and remaining resources
2. If preview_ready is missing:
   - Ensure runtime_ready, glyph_ready, font_ready are present (already in starting_stock)
   - Install text_ready if missing (using install_text)
   - Install screen_ready if missing (using install_screen)
   - Install preview_ready (using install_preview)
3. If print_ready is missing:
   - Inspect to identify any unmet prerequisites for print_ready
   - Install required components in appropriate sequence
   - Install print_ready (using install_print)
4. **Submit** using submit_installation when all three required outputs (export_ready, preview_ready, print_ready) are confirmed in available_outputs

## Cautions
- Installing components with unmet prerequisites will permanently void the image
- Each installation attempt consumes 1 work unit and 1 remaining call
- Submit only when all required outputs are explicitly confirmed in available_outputs
- If any installation fails, the entire work order is voided and must be restarted

Current observations and environment feedback always override this skill.
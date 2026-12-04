# Print Installation Dependency Chain

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component (print_ready) with minimal calls, ensuring all prerequisites are met and submitting immediately upon completion.

## Possible Strategies
1. **Verify current available outputs** to identify missing prerequisites for print_ready.
2. **Install only necessary components** in dependency order, avoiding redundant installations.
3. **Submit immediately** when print_ready is confirmed in available_outputs.

## Retrieved Lessons
- **Sequential Prerequisite Fulfillment**: From "sequential-prerequisite-fulfillment-and-immediate-submission-for-component-installation", ensure dependencies are met in sequence before installing the target component.
- **Print Prerequisite Management**: From "dependency-cu06-cu06-r06", note that print_ready may require untested dependencies (e.g., layout, raster, or export) not explicitly listed in tool descriptions.
- **Minimal Calls**: From "dependency-cu06-cu06-r05", prioritize direct installation of the required output if no prerequisites are explicitly defined.

## Execution Checklist
1. **Inspect** the current available_outputs to confirm glyph_ready and runtime_ready are present (as per starting_stock).
2. **Install missing prerequisites** for print_ready if any are identified (e.g., font, layout, or other unlisted dependencies).
3. **Install_print** to produce print_ready, ensuring no unmet prerequisites exist.
4. **Submit_installation** immediately after print_ready is confirmed in available_outputs.

## Cautions
- Avoid installing components with unmet prerequisites (e.g., print_ready may require layout_ready or export_ready, which are not explicitly stated).
- Do not assume dependencies based on prior failures (e.g., print_ready may require components not installed in this task).
- Submit immediately after achieving print_ready to minimize calls and avoid voiding the image.

Current observations and environment feedback always override this skill.
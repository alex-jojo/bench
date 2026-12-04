# Export and Print Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Print components on a blank image with minimal calls, ensuring both export_ready and print_ready are achieved before submission.

## Possible Strategies
Install Export and Print components directly since they are independent and no prerequisites are explicitly required for the target outputs. Verify readiness through inspection before submission.

## Retrieved Lessons
- dependency-cu05-cu05-r14: Print Installation Prerequisites with Reused Base Dependencies (suggests Print may have implicit dependencies but supplier-locked releases likely handle them)
- dependency-cu05-cu05-r16: Raster Installation with Reused Base Dependencies (confirms pattern of direct component installation when starting from blank image)
- dependency-cu05-cu05-r13: Print Component Installation Sequence with Reused Dependencies (indicates installation order flexibility for independent components)

## Execution Checklist
1. Use `inspect` to confirm no components are already ready (as per starting_stock).
2. Install `install_export` to produce `export_ready`.
3. Install `install_print` to produce `print_ready`.
4. Use `inspect` again to verify both `export_ready` and `print_ready` are present.
5. Execute `submit_installation` once both required outputs are confirmed.

## Cautions
- Installing components that are already ready will void the image.
- Must not exceed available work_units (11) or remaining_calls (13).
- Submit only when both required outputs are explicitly ready.
- If intermediate failures occur (e.g., missing prerequisites), inspect and adjust the sequence accordingly.

Current observations and environment feedback always override this skill.
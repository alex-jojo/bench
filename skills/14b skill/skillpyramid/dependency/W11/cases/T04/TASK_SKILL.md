# Shaped Joint Output Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Direct-output-production for generating the `output:shape_joint` when the workpiece has no prior processing history.

## Possible Strategies
Follow the workflow-composition pattern: inspect starting stock, execute shape_joint directly (as no dependencies are indicated), confirm output availability, and submit.

## Retrieved Lessons
- workflow-composition-for-output-production: Confirms the need to validate prerequisites and execute processing steps in dependency-compliant order.
- dependency-w11-r04: Shows that `shape_joint` can produce the required output when the activated joint is present, though this case assumes raw stock.
- dependency-w11-r20: Highlights the importance of inspecting preloaded outputs and avoiding redundant processing.

## Execution Checklist
1. **Inspect** to confirm `starting_stock` contains no prior processing operations.
2. **Execute `shape_joint`** to produce the shaped joint output (no prerequisites indicated in this case).
3. **Inspect again** to verify `output:shape_joint` is available in `available_outputs`.
4. **Submit** using `finish_work_order` to complete the work order.

## Cautions
- Ensure `work_units` are sufficient for processing (24 available, 1 unit needed for `shape_joint`).
- Avoid repeating operations that would scrap the workpiece (e.g., re-running `shape_joint` after successful execution).
- Verify through inspection that no conflicting operations were previously executed (e.g., `activate_joint` or `treat_core`).

Current observations and environment feedback always override this skill.
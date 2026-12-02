# Shaped Joint Production Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Direct-output-generation for producing the `output:shape_joint` when starting_stock contains no prior processing.

## Possible Strategies
1. Execute `shape_joint` directly if `output:activate_joint` is already present in starting_stock.
2. If `output:activate_joint` is missing, first execute `activate_joint` to satisfy prerequisites before running `shape_joint`.
3. Verify output availability through inspection before submission.

## Retrieved Lessons
- **dependency-w02-r04**: Confirms that `output:activate_joint` must be present in starting_stock for `shape_joint` to succeed. If absent, this step must be executed first.
- **dependency-w02-r12**: Highlights that `shape_joint` requires `output:activate_joint` as a prerequisite, even if other outputs (like `form_core` or `treat_core`) are present.

## Execution Checklist
1. Use `inspect` to confirm if `output:activate_joint` is available in starting_stock.
   - If available, proceed to step 2.
   - If not available, execute `activate_joint` first.
2. Execute `shape_joint` to generate the required `output:shape_joint`.
3. Use `inspect` again to confirm `output:shape_joint` is available in available_outputs.
4. Submit the completed work order using `finish_work_order`.

## Cautions
- Do not skip `activate_joint` if it is not present in starting_stock; this will cause a "missing_processing_prerequisite" error.
- Ensure `inspect` is used after each critical step to validate output availability and avoid unnecessary work unit expenditure.
- Respect single-use processing constraints: repeating a completed operation will scrap the workpiece.

Current observations and environment feedback always override this skill.
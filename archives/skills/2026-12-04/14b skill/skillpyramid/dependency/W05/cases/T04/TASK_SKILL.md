# Shaped Joint Production with Prerequisite Validation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Direct-output-generation for producing `output:shape_joint` when starting stock has no prior processing.

## Possible Strategies
Execute `shape_joint` directly if no prerequisites are required, validated via inspection. If prerequisites exist (e.g., `activate_joint`), integrate [reuse skill: core-formation-prerequisite-validation] before execution.

## Retrieved Lessons
- **dependency-w05-r12**: Confirmed `shape_joint` may require `activate_joint` as a prerequisite, but this is untested in the current context where starting stock has no prior processing.
- **dependency-w05-r14**: Emphasizes validating `shape_joint` availability before dependent operations, though not directly applicable here.
- **dependency-w05-r19**: Highlights the need to confirm all required outputs are present via inspection before submission.

## Execution Checklist
1. Use `inspect` to confirm `starting_stock` has no prior processing and `shape_joint` has no unlisted prerequisites.
2. Execute `shape_joint` to produce `output:shape_joint` (costs 1 work unit).
3. Use `inspect` again to verify `output:shape_joint` is in `available_outputs`.
4. Submit via `finish_work_order` once the target output is confirmed.

## Cautions
- Ensure `shape_joint` has no hidden prerequisites not mentioned in tool descriptions (e.g., `activate_joint` may be required in some contexts).
- Verify `starting_stock` status before assuming direct execution is valid.
- Confirm `work_units` (currently 24) are sufficient for processing.

Current observations and environment feedback always override this skill.
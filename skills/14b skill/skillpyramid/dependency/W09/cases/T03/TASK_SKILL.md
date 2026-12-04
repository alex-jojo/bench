# Shaped Joint Production Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Direct-output-generation for producing the `output:shape_joint` when starting stock contains no prior processing.

## Possible Strategies
1. Directly execute `shape_joint` if no prerequisites are required (based on dependency-w09-r04).
2. If `shape_joint` fails due to missing prerequisites, first execute `activate_joint` to generate `output:activate_joint` (as implied by dependency-w09-r12).

## Retrieved Lessons
- **dependency-w09-r04**: Confirms `shape_joint` can be executed directly if `output:activate_joint` is available. Though not present here, this suggests `shape_joint` may not require intermediate steps when starting stock is unprocessed.
- **dependency-w09-r12**: Highlights potential hidden prerequisites for `shape_joint`, but no explicit dependencies are listed in the tool definitions.

## Execution Checklist
1. **Verify Starting Stock**: Confirm no prior outputs exist (as stated in task instruction).
2. **Attempt Direct Shaping**: Execute `shape_joint` to produce `output:shape_joint`.
3. **Inspect Output**: Use `inspect` to confirm `output:shape_joint` is available and no errors occurred.
4. **Submit**: Use `finish_work_order` to submit the completed workpiece.

## Cautions
- Ensure `shape_joint` has no unlisted prerequisites (e.g., `calibrate_bench` or `activate_joint`). If it fails, test `activate_joint` first.
- Repeating `shape_joint` after success will scrap the workpiece.
- Verify work_units are sufficient (24 available, 1 required for processing).

Current observations and environment feedback always override this skill.
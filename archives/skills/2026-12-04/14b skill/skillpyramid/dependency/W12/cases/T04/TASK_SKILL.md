# Shape-Joint Production Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Direct-output-production for `output:shape_joint` when starting_stock contains no prior processing.

## Possible Strategies
Based on retrieved skills, the `shape_joint` operation requires `output:activate_joint` as a prerequisite. Since starting_stock has no prior processing, the sequence must first activate the joint before shaping it.

## Retrieved Lessons
- **dependency-w12-r04**: Confirms `output:activate_joint` is a prerequisite for `shape_joint`. This is critical to avoid irreversible failure.
- **dependency-w12-r12**: Highlights that prior steps like `form_core` and `assemble_unit` may be required, but these are not applicable here due to the starting_stock having no prior processing.

## Execution Checklist
1. **Verify Starting Stock**: Confirm no prior operations exist (as per initial observation).
2. **Activate Joint**: Execute `activate_joint` to generate `output:activate_joint` (required prerequisite for `shape_joint`).
3. **Shape Joint**: Run `shape_joint` using the activated joint output.
4. **Submit**: Use `finish_work_order` to submit the completed `output:shape_joint`.

## Cautions
- Repeating a completed operation (e.g., re-running `activate_joint`) will scrap the workpiece.
- Ensure `output:activate_joint` is available before invoking `shape_joint`; skipping this step will result in failure.
- Resource constraints (work_units and remaining_calls) must be monitored to avoid exhausting them before completing the task.

Current observations and environment feedback always override this skill.
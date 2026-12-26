# Shaped Joint Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Direct-output-production for the shaped joint output (output:shape_joint) when starting_stock contains no prior processing operations.

## Possible Strategies
Directly invoke the joint-shaping station to generate the required shaped joint output since no prior operations are listed in starting_stock. Verify output availability before submission.

## Retrieved Lessons
- **dependency-w07-r12**: Confirms that shaped joint production may require specific prerequisites, but this case explicitly has no prior processing.
- **dependency-w07-r03**: Supports direct production approaches when no prior steps are mandated.

## Execution Checklist
1. Use `inspect` to confirm starting_stock contains no prior processing outputs.
2. Execute `shape_joint` to produce the required output.
3. Use `inspect` again to verify output:shape_joint is available in available_outputs.
4. Submit via `finish_work_order` when the target is met.

## Cautions
- Ensure no hidden prerequisites exist despite starting_stock claims (e.g., implicit dependencies on activate_joint or form_core).
- Verify work_units availability (24 units present in this case) before execution.
- Avoid redundant operations that could scrap the workpiece (e.g., repeating shape_joint after success).

Current observations and environment feedback always override this skill.
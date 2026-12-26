# Activate Joint Direct Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Single-step output generation for the `output:activate_joint` target when no additional dependencies are required.

## Possible Strategies
Directly invoke the `activate_joint` tool since the required output is explicitly achievable with no missing dependencies based on the starting_stock. Verify existing resources first to avoid redundant processing.

## Retrieved Lessons
- **dependency-w03-r03** ("Direct Joint Activation for Target Output"): Confirms that when `output:activate_joint` is the target and no prior processing is required, the `activate_joint` tool can be executed directly.
- **dependency-w03-r19** ("Core Treatment and Joint Processing for Product-Luma"): Suggests that joint processing (including activation) is a standard step in product workflows, but does not imply additional dependencies for this specific task.

## Execution Checklist
1. Use `inspect` to confirm available outputs match the starting_stock description (treated core and calibrated fixture present, activated joint absent).
2. Execute `activate_joint` to generate the required output:activate_joint.
3. Submit via `finish_work_order` after verification.

## Cautions
- Ensure no hidden dependencies exist for `activate_joint` (e.g., implicit reliance on core treatment or fixture calibration not stated in tool definitions).
- Verify starting_stock contents match the task's initial observation before proceeding.
- Avoid reprocessing existing outputs (e.g., do not re-run `treat_core` or `calibrate_bench` unnecessarily).

Current observations and environment feedback always override this skill.
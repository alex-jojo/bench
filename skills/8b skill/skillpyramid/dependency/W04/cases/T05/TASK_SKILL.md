# Produce Activated Joint Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the `output:activate_joint` by directly activating the joint using the `activate_joint` tool, given the treated core is already present in starting stock.

## Possible Strategies
1. Confirm the treated core is available from starting stock.
2. Execute the `activate_joint` tool to generate the required output.
3. Submit the completed work order using `finish_work_order`.

## Retrieved Lessons
- **dependency-w04-r03**: Direct activation is valid when the treated core is present, as demonstrated by successful trajectory completion without requiring intermediate steps like `shape_joint`.
- **dependency-w04-r12**: While `shape_joint` is typically a prerequisite, this task bypasses it due to the treated core already being available in starting stock.
- **dependency-w04-r18**: Core preparation (e.g., `treat_core`) is foundational but not required for this specific target.

## Execution Checklist
- **State Check**: Verify `output:treat_core` is present in starting stock (confirmed in initial observation).
- **Action**: Run `activate_joint` to produce `output:activate_joint`.
- **State Check**: Confirm `output:activate_joint` is available via `inspect` (no additional calls needed if observation confirms it).
- **Action**: Submit work order using `finish_work_order` once target output is achieved.

## Cautions
- Assumes `activate_joint` does not require additional inputs beyond the treated core. If unexpected dependencies arise, use `inspect` to verify prerequisites.
- Ensure sufficient work units (24 available) and remaining calls (32) to complete steps without resource exhaustion.
- Avoid unnecessary steps like `shape_joint` or `form_core`, as they are not required for this target.

Current observations and environment feedback always override this skill.
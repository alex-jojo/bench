# Produce Shaped Joint Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Manufacturing-process to produce `output:shape_joint` as a standalone deliverable when starting stock contains no prior processing.

## Possible Strategies
Directly execute the `shape_joint` tool at the joint-shaping station to generate the required output, then submit via `finish_work_order`.

## Retrieved Lessons
- **form-core-output**: Core formation patterns show standalone operations can be executed without prerequisites when starting stock is unprocessed.
- **dependency-w06-r04**: Shaped joint production flow confirms `shape_joint` can be executed directly if no prior processing exists, though it may require `output:activate_joint` in other contexts.
- **dependency-w06-r12**: Resource management for shaping indicates single-use operations must be executed carefully to avoid scrapping the workpiece.

## Execution Checklist
1. Confirm starting stock contains no prior processing outputs (as specified in task instruction).
2. Execute `shape_joint` at the joint-shaping station (consumes 1 work unit).
3. Use `inspect` to verify `output:shape_joint` is available in available_outputs.
4. Submit via `finish_work_order` to complete the work order.

## Cautions
- Avoid redundant operations: Repeating `shape_joint` after completion will permanently scrap the workpiece.
- Ensure no hidden prerequisites exist: While `shape_joint` appears standalone here, other contexts may require `output:activate_joint` or `output:form_core` as prerequisites.
- Monitor work units: Ensure sufficient work units (minimum 1) are available before executing `shape_joint`.

Current observations and environment feedback always override this skill.
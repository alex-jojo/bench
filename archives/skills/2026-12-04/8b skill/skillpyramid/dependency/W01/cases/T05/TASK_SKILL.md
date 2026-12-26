# Produce Shaped Joint Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the `output:shape_joint` directly using the joint-shaping station when no prerequisites are required.

## Possible Strategies
1. Execute the `shape_joint` tool directly since no prerequisites are listed in starting_stock
2. Verify output availability via inspection
3. Submit completed workpiece using `finish_work_order`

## Retrieved Lessons
- Use `shape_joint` tool directly when no prerequisites are present
- Confirm output availability through inspection
- Submit using `finish_work_order` when target output is achieved

## Execution Checklist
- [ ] Verify starting_stock contains no processed outputs
- [ ] Execute `shape_joint` tool to produce output:shape_joint
- [ ] Inspect to confirm `output:shape_joint` appears in `available_outputs`
- [ ] Submit using `finish_work_order` to complete the task

## Cautions
- Ensure no missing prerequisites from starting_stock
- Verify tool availability in action_space
- Do not execute if prerequisites (calibrate_bench, form_core, activate_joint) are missing
- Confirm submission tool `finish_work_order` is available

Current observations and environment feedback always override this skill.
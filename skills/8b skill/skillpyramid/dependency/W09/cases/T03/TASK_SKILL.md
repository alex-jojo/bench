# Produce Shaped Joint Output Directly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the `output:shape_joint` by executing the shape_joint tool directly when prerequisites are confirmed via inspection, without requiring intermediate steps.

## Possible Strategies
1. Confirm starting_stock state via inspection to verify prerequisites
2. Execute shape_joint tool directly if prerequisites are met
3. Verify output availability before submission

## Retrieved Lessons
- **dependency-w09-r12**: Use direct-tool-execution for shaped joint output when prerequisites are confirmed
- **direct-tool-execution**: Execute tools directly with confirmed prerequisites

## Execution Checklist
1. **Inspect** the workpiece to confirm prerequisites (`treat_core` from starting_stock, and any other required inputs for `shape_joint`)
2. **Execute** the `shape_joint` tool to produce `output:shape_joint`
3. **Inspect** again to confirm `output:shape_joint` is available in `available_outputs`
4. **Submit** via `finish_work_order` for local target acceptance

## Cautions
- Ensure `treat_core` (from starting_stock) and other prerequisites are confirmed via inspection before executing
- Verify `shape_joint` is explicitly defined in the work order and available in action_space
- Confirm sufficient work_units (24 available) for single operation
- Do not execute if prerequisites are unverified to avoid `missing_processing_prerequisite` errors

Current observations and environment feedback always override this skill.
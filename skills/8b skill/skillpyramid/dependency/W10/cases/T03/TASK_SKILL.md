# Produce Shaped Joint Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the `output:shape_joint` directly using the shape_joint tool when no prerequisites are needed, based on the empty starting_stock.

## Possible Strategies
1. Execute the `shape_joint` tool directly since no prerequisites are listed in starting_stock.
2. Verify the tool's output appears in available_outputs after execution.

## Retrieved Lessons
- **execute-tool-directly**: Execute tools directly when prerequisites are met in starting_stock.
- **dependency-w10-r12**: Confirms `shape_joint` requires `calibrate_bench` and `activate_joint`, but starting_stock is explicitly empty, so these prerequisites are not available.
- **dependency-w10-r04**: Requires `output:activate_joint` in starting_stock, which is absent here.

## Execution Checklist
1. Confirm `starting_stock` has no listed operations (as per task instruction).
2. Execute `shape_joint` tool directly.
3. Inspect to verify `output:shape_joint` appears in `available_outputs`.
4. Submit using `finish_work_order` once confirmed.

## Cautions
- Assumes no hidden prerequisites for `shape_joint`; if execution fails, verify if `activate_joint` or `calibrate_bench` are implicitly required despite starting_stock being empty.
- Proceed only if `shape_joint` can be executed without intermediate steps.
Current observations and environment feedback always override this skill.
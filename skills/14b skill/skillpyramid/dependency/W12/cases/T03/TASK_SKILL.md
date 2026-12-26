# Assembly-Station Output Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the `output:assemble_unit` (assembly-station output) when the workpiece has no prior processing history, leveraging direct execution and verification.

## Possible Strategies
Directly execute `assemble_unit` since no prerequisites are listed in the starting_stock. Validate output availability via inspection and submit using `finish_work_order`.

## Retrieved Lessons
- **dependency-w12-r13** (Assembly-Station Output Production with Prerequisite Validation): Provides validation framework, though no prerequisites are required here due to empty starting_stock.
- **dependency-w12-r19** (Product-orion Assembly Workflow with Prerequisite Validation): Confirms assembly sequence patterns, but this task requires only the assembly step.
- **dependency-w12-r07** (Product-Orion Assembly Sequence with Reused Core Treatment): Shows output validation patterns, but no core treatment steps are needed here.

## Execution Checklist
1. Confirm `starting_stock` contains no prior outputs (as per initial observation).
2. Execute `assemble_unit` to produce `output:assemble_unit` (assembly-station output).
3. Use `inspect` to verify availability of `output:assemble_unit` and ensure no processing errors.
4. Submit via `finish_work_order` to complete the work order.

## Cautions
- Do not assume hidden prerequisites since `starting_stock` is explicitly empty.
- Ensure `work_units` (24 available) are sufficient before executing `assemble_unit` (costs 1 work unit).
- Verify submission tool (`finish_work_order`) matches the target type (local order requiring named output).

Current observations and environment feedback always override this skill.
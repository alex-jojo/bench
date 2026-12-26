# Assembly-Unit Production with Pre-Existing Treated Core

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce `output:assemble_unit` by executing the assembly station when the required `output:treat_core` is already present in the starting stock, avoiding unnecessary intermediate steps.

## Possible Strategies
Directly execute the `assemble_unit` tool after verifying the presence of `output:treat_core` in the starting stock, as no additional prerequisites are required for this specific target.

## Retrieved Lessons
- **form-core-output**: Indicates core formation is a prerequisite for assembly operations in other contexts, but not required here since `output:treat_core` is already present.
- **dependency-w06-r05**: Demonstrates assembly-station output production with core reuse, but this case avoids redundant core formation steps.
- **dependency-w06-r14**: Shows that `assemble_unit` may have hidden prerequisites, but this trajectory confirms it is executable with `output:treat_core` alone.

## Execution Checklist
1. Use `inspect` to confirm `output:treat_core` is available in the starting stock.
2. Execute `assemble_unit` at the assembly station (consumes 1 work unit).
3. Use `inspect` to verify `output:assemble_unit` is now available.
4. Submit via `finish_work_order` to complete the work order.

## Cautions
- Verify that `output:treat_core` is sufficient for `assemble_unit` (no hidden prerequisites).
- Avoid redundant steps like `form_core` or `treat_core` since they are not required here.
- Ensure `work_units` are sufficient (minimum 1 unit for `assemble_unit`).

Current observations and environment feedback always override this skill.
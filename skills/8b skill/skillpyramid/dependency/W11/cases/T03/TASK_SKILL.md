# Produce Assembly-Station Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the `output:assemble_unit` deliverable by fulfilling its prerequisites and submitting the completed workpiece.

## Possible Strategies
1. **Prerequisite Fulfillment**: Ensure `output:form_core` is completed before executing `assemble_unit` (as inferred from dependency-w11-r05 and dependency-w11-r13).
2. **Direct Execution**: Run `assemble_unit` once prerequisites are met.
3. **Submission**: Use `finish_work_order` to submit the completed `assemble_unit` output.

## Retrieved Lessons
- **dependency-w11-r05**: `form_core` is a prerequisite for `assemble_unit`, even if not explicitly listed in starting_stock.
- **dependency-w11-r13**: Missing prerequisites like `form_core` directly cause failures, as seen in trajectory failures.
- **dependency-w11-r08**: Sequential processing is critical; `form_core` must precede `assemble_unit`.

## Execution Checklist
1. **Verify Starting Stock**: Confirm no prior operations (`inspect` tool if needed).
2. **Run Core-Forming**: Execute `form_core` to generate `output:form_core`.
3. **Run Assembly**: Execute `assemble_unit` after `form_core` is complete.
4. **Submit Output**: Use `finish_work_order` to submit `output:assemble_unit` as the target deliverable.

## Cautions
- **Prerequisite Dependency**: Assume `form_core` is required unless explicitly stated otherwise. Missing it will cause failure.
- **Resource Management**: Ensure sufficient work units (24 available; `form_core` and `assemble_unit` cost 1 unit each).
- **Order Sensitivity**: Do not skip `form_core` before `assemble_unit`—dependency order is critical.
- **Submission Tool**: Always use `finish_work_order` for local orders, not `deliver`.

Current observations and environment feedback always override this skill.
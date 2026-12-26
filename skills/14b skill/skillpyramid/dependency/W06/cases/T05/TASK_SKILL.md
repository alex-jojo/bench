# Produce Tuning-Station Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the `output:tune_unit` by executing the tuning station as a standalone operation, leveraging pre-existing components in starting_stock.

## Possible Strategies
Directly execute the tuning station to produce `output:tune_unit` since all prerequisite components (assembly-station output, shaped joint, treated core, etc.) are already present in starting_stock.

## Retrieved Lessons
- **form-core-output**: Confirms core-formation process validation and reuse patterns.
- **dependency-w06-r07**: Highlights that `tune_unit` requires sequential execution of `shape_joint`, `assemble_unit`, `calibrate_bench`, and `tune_unit`, but these are already satisfied by starting_stock.
- **dependency-w06-r17**: Emphasizes that `tune_unit` requires `assemble_unit` (already present) but no other unmet dependencies.

## Execution Checklist
1. Use `inspect` to confirm all required starting_stock components are available (assembly-station output, shaped joint, treated core, formed core, activated joint).
2. Execute `tune_unit` at the tuning station to produce `output:tune_unit`.
3. Use `inspect` again to verify `output:tune_unit` is present in available_outputs.
4. Submit via `finish_work_order` to complete the work order.

## Cautions
- Do not repeat operations like `assemble_unit` or `shape_joint` as they would scrap the workpiece.
- Ensure `work_units` are sufficient (1 unit consumed by `tune_unit`).
- Verify `tune_unit` has no hidden prerequisites not covered by starting_stock.

Current observations and environment feedback always override this skill.
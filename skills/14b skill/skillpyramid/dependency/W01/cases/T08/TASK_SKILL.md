# Product-Luma Assembly Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified `product-luma` by executing required tools in sequence, reusing atomic operations for core/joint outputs

## Possible Strategies
Leverage pre-existing treated core, activated joint, and formed core outputs to complete remaining assembly, tuning, and packaging steps required for product-luma qualification

## Retrieved Lessons
- **dependency-w01-r18**: Confirmed that core treatment, joint shaping, and fixture calibration are preparatory steps for product-luma. Final submission requires additional assembly and packaging steps.
- **dependency-w01-r05**: Validated that form_core requires treat_core as prerequisite, but this is already satisfied in starting_stock.
- **dependency-w01-r08**: Demonstrated that shape_joint, assemble_unit, calibrate_bench, tune_unit, and package_unit form a valid sequence for product delivery when core/joint outputs are pre-prepared.

## Execution Checklist
1. Use `inspect` to confirm available_outputs and verify starting_stock contains:
   - `output:treat_core`
   - `output:form_core`
   - `output:activate_joint`
2. Execute `shape_joint` to produce required shaped joint output (not present in starting_stock)
3. Execute `assemble_unit` after confirming prerequisites are met
4. Execute `calibrate_bench` to produce calibrated fixture output
5. Execute `tune_unit` after confirming prerequisites are met
6. Execute `package_unit` after confirming prerequisites are met
7. Submit via `finish_work_order` when all required outputs are available

## Cautions
- Avoid reprocessing already-present outputs (treated core, activated joint, formed core) as this would scrap the workpiece
- Confirm assembly order compliance with product-luma acceptance rules (calibrate_bench must precede tuning and packaging)
- Verify that all required outputs for product-luma are included in the acceptance rule (may require additional steps beyond this sequence)

Current observations and environment feedback always override this skill.
# Product Vela Sequential Processing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce a qualified product-vela by sequentially executing core formation, joint shaping, calibration, assembly, tuning, and packaging steps, leveraging pre-existing treated core and activated joint outputs from starting stock.

## Possible Strategies
1. Execute core formation (`form_core`) using the pre-existing treated core output.
2. Shape the activated joint (`shape_joint`) using the pre-existing activated joint output.
3. Calibrate the workstation (`calibrate_bench`) to ensure precision.
4. Assemble the unit (`assemble_unit`) using the formed core and shaped joint.
5. Tune the assembled unit (`tune_unit`) for functionality.
6. Package the final product (`package_unit`) to meet delivery standards.
7. Submit the completed product via `finish_work_order` as the designated submission tool.

## Retrieved Lessons
- **Sequential Processing**: Core formation, joint shaping, calibration, assembly, tuning, and packaging must be executed in sequence (from `sequential-processing-for-product-delivery`).
- **Prerequisite Management**: Pre-existing `treat_core` and `activate_joint` eliminate the need for redundant steps (from `dependency-w05-r20`).
- **Submission Tool**: Use `finish_work_order` instead of `deliver` as specified in the task context (from `dependency-w05-r20`).

## Execution Checklist
1. **Confirm Inputs**: Verify `output:treat_core` (available) and `output:activate_joint` (available) are present in starting stock.
2. **Form Core**: Run `form_core` (requires `treat_core` from starting stock).
3. **Shape Joint**: Run `shape_joint` (requires `activate_joint` from starting stock).
4. **Calibrate Bench**: Run `calibrate_bench` (no prerequisites beyond starting stock).
5. **Assemble Unit**: Run `assemble_unit` (requires `form_core` and `shape_joint`).
6. **Tune Unit**: Run `tune_unit` (requires `assemble_unit` and `calibrate_bench`).
7. **Package Unit**: Run `package_unit` (requires all prior outputs).
8. **Final Submission**: Use `finish_work_order` to submit the product-vela (requires all outputs in the sequence).

## Cautions
- **No Repeats**: Reusing completed operations (e.g., re-running `form_core`) will permanently scrap the workpiece.
- **Missing Steps**: Omitting any step (e.g., skipping `package_unit`) prevents successful submission.
- **Resource Limits**: Monitor work units (24 available) and remaining calls (32) to avoid premature termination.
- **Submission Tool**: Only use `finish_work_order` for product delivery; `deliver` is not applicable here.

Current observations and environment feedback always override this skill.
# Product Orion Activation Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce a qualified product-orion by sequentially activating joints, shaping, calibrating, and tuning when starting_stock contains no pre-existing outputs.

## Possible Strategies
1. **Activate Joint First**: Since starting_stock has no operations, begin with `activate_joint` to create the required `output:activate_joint`.
2. **Sequential Processing**: Follow with `shape_joint` (requires activated joint), `calibrate_bench` (for tuning preparation), and `tune_unit` to meet product-orion acceptance rules.
3. **Direct Submission**: Use `finish_work_order` after completing all required outputs.

## Retrieved Lessons
- **direct-processing-with-prerequisite**: Validate prerequisites before tool execution (e.g., `activate_joint` must run first for `shape_joint`).
- **dependency-w11-r07**: Product-orion requires `activated_joint`, `shape_joint`, `calibrate_bench`, and `tune_unit` outputs in sequence.
- **dependency-w11-r09**: Resource efficiency is critical (24 work units available for 4 steps).

## Execution Checklist
1. **Check Starting Stock**: Confirm no pre-existing outputs via `inspect`.
2. **Activate Joint**: Execute `activate_joint` (costs 1 work unit).
3. **Shape Joint**: Run `shape_joint` (costs 1 work unit, requires `output:activate_joint`).
4. **Calibrate Bench**: Execute `calibrate_bench` (costs 1 work unit).
5. **Tune Unit**: Run `tune_unit` (costs 1 work unit, requires `output:calibrate_bench`).
6. **Final Submission**: Use `finish_work_order` to submit all required outputs.

## Cautions
- **No Reprocessing**: Starting_stock has no outputs; all steps are required.
- **Resource Limits**: 4 work units used (leaves 20), 7 calls used (leaves 25).
- **Order Sensitivity**: Skipping `calibrate_bench` would fail `tune_unit`.
- **Submission Dependency**: All four outputs (`activate_joint`, `shape_joint`, `calibrate_bench`, `tune_unit`) must be present for `finish_work_order` to succeed.

Current observations and environment feedback always override this skill.
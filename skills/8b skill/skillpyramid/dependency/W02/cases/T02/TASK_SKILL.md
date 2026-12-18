# Product-Luma Assembly Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified product-luma by executing core preparation, joint activation, unit assembly, and final submission in the correct sequence.

## Possible Strategies
1. **Core Preparation**: Use `form_core` to create a formed core from the starting stock's treated core.
2. **Joint Activation**: Activate joints using the treated core from starting stock.
3. **Joint Shaping**: Shape the activated joints for assembly.
4. **Fixture Calibration**: Calibrate the bench to align with assembled components.
5. **Unit Assembly**: Combine formed core, activated joints, and calibrated fixtures into a functional unit.
6. **Final Submission**: Submit the completed product-luma using `finish_work_order`.

## Retrieved Lessons
- **Core Formation First** (from dependency-w02-r05): `form_core` must precede joint operations as the treated core (starting stock) is a prerequisite.
- **Sequential Processing** (from dependency-w02-r09): Outputs must be generated in order: `form_core` → `activate_joint` → `shape_joint` → `calibrate_bench` → `assemble_unit`.
- **Direct Submission** (from dependency-w02-r03): Use `finish_work_order` once all required outputs are available, as product-luma acceptance requires all intermediate outputs.

## Execution Checklist
1. **Check Starting Stock**: Confirm `treat_core` (starting stock) is available.
2. **Form Core**: Execute `form_core` to produce `output:form_core` (1 work unit).
3. **Activate Joint**: Run `activate_joint` using `treat_core` (1 work unit).
4. **Shape Joint**: Use `shape_joint` with `output:activate_joint` (1 work unit).
5. **Calibrate Bench**: Perform `calibrate_bench` (1 work unit).
6. **Assemble Unit**: Execute `assemble_unit` with `output:form_core`, `output:activate_joint`, `output:shape_joint`, and `output:calibrate_bench` (1 work unit).
7. **Final Submission**: Use `finish_work_order` to submit `product-luma` (0 work units).

## Cautions
- **Strict Order**: Missing steps (e.g., skipping `calibrate_bench`) will scrap the workpiece.
- **Resource Limits**: 5 work units are consumed (within 24 available), leaving 19 for potential retries.
- **No Packaging**: This workflow excludes `package_unit` as product-luma acceptance does not require it.
- **Submission Validation**: Ensure all outputs (`form_core`, `activate_joint`, `shape_joint`, `calibrate_bench`, `assemble_unit`) are available before using `finish_work_order`.

Current observations and environment feedback always override this skill.
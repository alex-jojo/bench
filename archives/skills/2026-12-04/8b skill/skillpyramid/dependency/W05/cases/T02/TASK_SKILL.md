# Product Vela Sequential Processing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce a qualified product-vela by sequentially executing core formation, joint shaping, calibration, assembly, tuning, and packaging operations using available processing tools.

## Possible Strategies
1. Execute core formation and treatment using `form_core` (requires `treat_core` from starting stock)
2. Shape and activate joints using `shape_joint` (requires `activate_joint` from starting stock)
3. Calibrate the fixture using `calibrate_bench`
4. Assemble the unit using `assemble_unit` (requires formed core and shaped joint)
5. Tune the assembly using `tune_unit` (requires assembled unit and calibrated fixture)
6. Package the finished product using `package_unit` (requires all prior outputs)
7. Submit the completed product using `finish_work_order`

## Retrieved Lessons
- **Core Formation**: `form_core` must precede assembly and tuning (from sequential-processing-for-product-delivery)
- **Joint Preparation**: `shape_joint` requires `activate_joint` from starting stock (from dependency-w05-r08)
- **Calibration Dependency**: `calibrate_bench` is required before assembly (from dependency-w05-r10)
- **Submission Tool**: Use `finish_work_order` instead of `deliver` as specified in the task (from dependency-w05-r20)

## Execution Checklist
- Confirm `treat_core` and `activate_joint` are available from starting stock
- Execute `form_core` to produce `output:form_core`
- Run `shape_joint` to generate `output:shape_joint`
- Use `calibrate_bench` to produce `output:calibrate_bench`
- Apply `assemble_unit` to create `output:assemble_unit` (requires `form_core` and `shape_joint`)
- Execute `tune_unit` to generate `output:tune_unit` (requires `assemble_unit` and `calibrate_bench`)
- Run `package_unit` to create `output:package_unit` (requires all prior outputs)
- Verify all required outputs are available via `inspect`
- Submit using `finish_work_order` when all processing steps are complete

## Cautions
- Ensure all prior steps complete successfully before proceeding
- Monitor work units (24 available) and remaining calls (32)
- Verify outputs from each processing step before using them as inputs
- Avoid repeating completed operations to prevent workpiece scrapping
- Confirm `finish_work_order` is the correct submission tool for this task
- If any step fails, inspect available_outputs and retry missing operations
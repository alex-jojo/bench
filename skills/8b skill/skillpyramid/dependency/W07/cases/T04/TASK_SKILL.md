# Product Delivery Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver a qualified product by sequentially executing core formation, joint shaping, assembly, calibration, tuning, packaging, and final delivery steps using the activated joint from starting stock.

## Possible Strategies
1. **Direct Joint Shaping**: Use `shape_joint` on the pre-existing `activate_joint` from starting stock to produce `shape_joint` (no intermediate steps required).
2. **Core Formation**: Execute `form_core` to generate the formed core (prerequisite for assembly).
3. **Unit Assembly**: Assemble the unit using the formed core and shaped joint.
4. **Fixture Calibration**: Calibrate the bench to ensure precision before tuning.
5. **Tuning**: Finalize functional readiness with `tune_unit`.
6. **Packaging**: Prepare the product for delivery via `package_unit`.
7. **Delivery**: Submit the completed product using `deliver` once all outputs are available.

## Retrieved Lessons
- **Direct Joint Shaping**: If `activate_joint` is present, `shape_joint` can be applied directly (from `dependency-w07-r04`).
- **Sequential Processing**: Core formation (`form_core`) and assembly (`assemble_unit`) must follow joint shaping (from `product-delivery-workflow`).
- **Calibration Dependency**: `calibrate_bench` must precede `tune_unit` to ensure fixture precision (from `dependency-w07-r08`).
- **Delivery Condition**: `deliver` requires all outputs from `form_core`, `assemble_unit`, `calibrate_bench`, `tune_unit`, and `package_unit` (from `product-delivery-workflow`).

## Execution Checklist
- **Confirm `activate_joint` is available** (starting stock).  
- **Run `shape_joint`** to produce `output:shape_joint` (required for assembly).  
- **Execute `form_core`** to generate `output:form_core` (prerequisite for assembly).  
- **Perform `assemble_unit`** using `form_core` and `shape_joint` outputs.  
- **Calibrate bench with `calibrate_bench`** to ensure precision.  
- **Tune unit via `tune_unit`** for quality assurance.  
- **Package unit using `package_unit`** to prepare for delivery.  
- **Inspect outputs** with `inspect` to verify all required outputs (`form_core`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`) are present.  
- **Submit product for delivery** using `deliver` when all prerequisites are met.

## Cautions
- **Prerequisite Order**: Skipping `shape_joint` or `form_core` will invalidate assembly and subsequent steps.  
- **Resource Limits**: Ensure sufficient work units (minimum 24) for sequential processing.  
- **No Parallel Processing**: Steps must follow the defined order to avoid prerequisite failures.  
- **Inspection Required**: Verify all outputs are available before invoking `deliver` to prevent rejection.  
- **Starting Stock Dependency**: The workflow assumes `activate_joint` is pre-present; reprocessing it is unnecessary and wasteful.  

Current observations and environment feedback always override this skill.
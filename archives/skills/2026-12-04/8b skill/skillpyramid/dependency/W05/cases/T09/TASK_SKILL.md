# Product Delivery Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute a standardized sequence of processing steps to produce and deliver a qualified product, ensuring all required outputs are generated in the correct order.

## Possible Strategies
1. Use `form_core` with `treat_core` (starting stock) to create the formed core
2. Use `shape_joint` with `activate_joint` (starting stock) to create the shaped joint
3. Assemble unit using formed core and shaped joint
4. Calibrate fixture before assembly
5. Tune unit after assembly and calibration
6. Package unit with all prior outputs
7. Submit via `deliver` after completing all steps

## Retrieved Lessons
- **Core Formation**: Requires `treat_core` from starting stock (sequential-processing-for-product-delivery)
- **Joint Shaping**: Requires `activate_joint` from starting stock (dependency-w05-r08)
- **Calibration Dependency**: Must occur before assembly (dependency-w05-r10)
- **Submission Requirements**: `deliver` needs all intermediate outputs (dependency-w05-r20)

## Execution Checklist
- Confirm `treat_core` and `activate_joint` are available from starting stock
- Execute `form_core` (input: treat_core) → produces form_core
- Execute `shape_joint` (input: activate_joint) → produces shape_joint
- Execute `assemble_unit` (inputs: form_core, shape_joint) → produces assemble_unit
- Execute `calibrate_bench` → produces calibrate_bench
- Execute `tune_unit` (inputs: assemble_unit, calibrate_bench) → produces tune_unit
- Execute `package_unit` (inputs: all prior outputs) → produces package_unit
- Inspect available_outputs to confirm all required outputs are present
- Submit via `deliver` when all outputs are available

## Cautions
- Do not repeat any completed operation (e.g., reusing `form_core` after it was already processed)
- Ensure all prerequisites are met before executing each step
- Monitor work units (7 used for processing, 17 remaining) and remaining calls (32)
- Package_unit is required for delivery acceptance (dependency-w05-r20)
- Starting stock includes `activate_joint` and `treat_core` but they are not directly consumed by the processing steps
Current observations and environment feedback always override this skill.
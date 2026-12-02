# Product Delivery Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver a qualified product by executing required processing steps in sequential order using direct tool application when inputs are available, ensuring all acceptance criteria are met before delivery.

## Possible Strategies
1. Verify starting stock contains treated core (already present)
2. Perform core formation using available treated core
3. Shape joint using formed core output
4. Assemble unit with formed core and shaped joint
5. Calibrate bench to ensure tuning station readiness
6. Tune assembled unit using calibration
7. Package final product
8. Submit for delivery

## Retrieved Lessons
- **Direct Core Formation**: Use `form_core` directly when `treat_core` is available in starting stock (dependency-w10-r02)
- **Sequential Processing**: Execute steps in fixed order for delivery acceptance (sequential-processing-product-delivery)
- **Tool Dependency**: `shape_joint` requires `form_core` output (dependency-w10-r09)
- **Calibration Requirement**: `calibrate_bench` is mandatory before `tune_unit` (dependency-w10-r09)

## Execution Checklist
1. **Inspect** to confirm `treat_core` is in `starting_stock` (already present)
2. **Run `form_core`** to produce formed core (input: `treat_core`)
3. **Run `shape_joint`** to produce shaped joint (input: `form_core` output)
4. **Run `assemble_unit`** using `form_core` and `shape_joint` outputs
5. **Run `calibrate_bench`** to prepare tuning station
6. **Run `tune_unit`** using `assemble_unit` output and calibration
7. **Run `package_unit`** to prepare for delivery
8. **Deliver** the packaged unit using `deliver` tool

## Cautions
- Ensure all prerequisites are met before tool application (e.g., `form_core` before `shape_joint`)
- Monitor remaining work units (24 available) and calls (32 remaining)
- Avoid repeating completed operations (single-use constraint)
- Verify all required outputs are in `available_outputs` before submission
- `calibrate_bench` is mandatory for `tune_unit` unless pre-calibrated state is explicitly verified
- Submission requires all outputs in the acceptance rule to be fulfilled

Current observations and environment feedback always override this skill.
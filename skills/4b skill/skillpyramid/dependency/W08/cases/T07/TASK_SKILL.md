# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To produce and deliver a qualified product by executing necessary processing steps leveraging pre-existing starting stock outputs.

## Possible Strategies
Follow the sequence of core-formation → assembly → calibration → tuning → packaging → delivery, utilizing pre-supplied treated core, formed core, and activated joint outputs.

## Retrieved Lessons
- **product-manufacturing-process-workflow**: Sequential workflow structure for core treatment, formation, assembly, calibration, tuning, and packaging.
- **dependency-w08-r10**: Core-formation and joint-activation as prerequisites, with assembly as a critical step.
- **dependency-w08-r09**: Assembly, calibration, tuning, and packaging as required steps for delivery.

## Execution Checklist
1. **Assemble Unit**: Run `assemble_unit` using pre-supplied `form_core` and `shape_joint` (already available in starting stock).
2. **Calibrate Bench**: Execute `calibrate_bench` after assembly to ensure fixture readiness.
3. **Tune Unit**: Run `tune_unit` following calibration to adjust the unit.
4. **Package Unit**: Use `package_unit` to finalize the product for delivery.
5. **Deliver**: Submit via `deliver` when all required outputs (`assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`) are present.

## Cautions
- **Resource Constraints**: Work units (24) must be managed efficiently; avoid redundant steps.
- **Order Dependency**: Calibration and tuning must follow assembly to meet acceptance criteria.
- **Starting Stock**: Pre-supplied `form_core`, `treat_core`, `shape_joint`, and `activate_joint` are critical for skipping redundant processing.
- **Final Check**: Use `inspect` to verify all outputs are available before submission.

Current observations and environment feedback always override this skill.
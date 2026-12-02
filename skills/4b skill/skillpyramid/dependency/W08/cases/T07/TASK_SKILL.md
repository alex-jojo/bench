# Product Delivery Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A sequential task schema for executing ordered processing steps to produce a product, ensuring all intermediate outputs are generated before final submission.

## Possible Strategies
- Leverage pre-existing treated core and activated joint outputs to assemble the product.
- Follow the sequence of calibration, assembly, tuning, and packaging to meet delivery requirements.
- Use the `deliver` tool once all required outputs are validated.

## Retrieved Lessons
- **Sequential Processing Pattern**: Execute steps in order, ensuring each output is available before the next.
- **Dependency-w08-r08**: The sequence includes calibration, assembly, tuning, and packaging to meet delivery criteria.
- **Dependency-w08-r01**: Pre-existing treated core and activated joint outputs can be used directly.

## Execution Checklist
1. **Calibrate Bench**: Run `calibrate_bench` to produce `output:calibrate_bench` (required for assembly).
2. **Assemble Unit**: Use `assemble_unit` with pre-supplied `form_core` and `activate_joint` to generate `output:assemble_unit`.
3. **Tune Unit**: Apply `tune_unit` to the assembled unit to produce `output:tune_unit`.
4. **Package Unit**: Run `package_unit` on the tuned unit to generate `output:package_unit`.
5. **Deliver**: Submit the packaged unit using `deliver` when all outputs are validated.

## Cautions
- Single-use processing: Do not repeat operations on completed outputs.
- Ensure all prerequisites (e.g., `calibrate_bench`) are met before proceeding.
- Final submission occurs only after all required outputs are validated via inspection.

Current observations and environment feedback always override this skill.
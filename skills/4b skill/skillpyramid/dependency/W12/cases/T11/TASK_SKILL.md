# Product Delivery Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute a sequential workflow to produce and deliver a qualified product using pre-supplied starting materials and required processing steps.

## Possible Strategies
1. Start with pre-supplied treated core and formed core.
2. Sequentially apply joint shaping, activation, assembly, calibration, tuning, and packaging.
3. Use `deliver` only when all required outputs are met.

## Retrieved Lessons
- **sequential-processing-for-product-delivery**: Workflow structure for stepwise processing.
- **dependency-w12-r08**: Core processing sequence (shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit).
- **dependency-w12-r09**: Product assembly logic requiring all intermediate outputs.

## Execution Checklist
1. **Shape Joint**: Run `shape_joint` to produce shaped joint (requires formed core from starting stock).
2. **Activate Joint**: Run `activate_joint` to produce activated joint (requires shaped joint from previous step).
3. **Assemble Unit**: Run `assemble_unit` to produce assembled unit (requires activated joint from previous step).
4. **Calibrate Bench**: Run `calibrate_bench` to produce calibrated fixture (no prerequisites beyond starting stock).
5. **Tune Unit**: Run `tune_unit` to produce tuned unit (requires assembled unit from previous step).
6. **Package Unit**: Run `package_unit` to produce packaged unit (requires tuned unit from previous step).
7. **Deliver**: Use `deliver` when all outputs (package_unit, assemble_unit, etc.) are present.

## Cautions
- Ensure all required outputs are available before proceeding to avoid irreversible failures.
- Avoid redundant processing of pre-existing materials (e.g., no need to re-run `form_core` or `treat_core`).
- Monitor work units; each processing step consumes one unit. Starting resources: 24 work units.
- Verify that the final product meets all acceptance criteria before submission.
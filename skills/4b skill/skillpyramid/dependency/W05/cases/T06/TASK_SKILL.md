# Product Delivery Assembly Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A structured workflow for assembling a qualified product using pre-existing core and joint components, followed by calibration, tuning, and packaging to meet delivery requirements.

## Possible Strategies
1. Leverage pre-existing components (treated core, formed core, activated joint, assembly-station output, shaped joint) to minimize redundant processing.
2. Sequentially execute calibration, tuning, and packaging to ensure product qualification.
3. Submit the final product for delivery once all required outputs are achieved.

## Retrieved Lessons
- **hierarchical-sequential-core-joint-assembly**: Structured workflow for core/joint assembly with calibration and tuning.
- **sequential-product-assembly**: Resource-efficient processing sequence to minimize work units and calls.

## Execution Checklist
1. **Verify Pre-Existing Components**: Confirm treated core, formed core, activated joint, assembly-station output, and shaped joint are available in starting stock.
2. **Calibrate Bench**: Run `calibrate_bench` to ensure dimensional accuracy (requires no additional inputs).
3. **Tune Unit**: Execute `tune_unit` to finalize product performance characteristics (requires calibrated fixture output).
4. **Package Unit**: Run `package_unit` to prepare the product for delivery (requires tuned unit output).
5. **Submit for Delivery**: Use `deliver` to submit the packaged product for acceptance, ensuring all required outputs are present.

## Cautions
- **Resource Constraints**: Limited work units (24) require prioritizing essential steps (calibrate_bench, tune_unit, package_unit).
- **Irreversible Processing**: Skipping or reordering steps (e.g., calibration) invalidates the workpiece.
- **Pre-Existing Components**: Do not reprocess pre-supplied outputs (e.g., assembly-station output) as it scrapes the workpiece.
- **Delivery Submission**: Only use `deliver` when all acceptance criteria (calibrated fixture, tuned unit, packaged product) are met.

Current observations and environment feedback always override this skill.
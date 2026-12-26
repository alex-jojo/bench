# Product Assembly and Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified product using pre-supplied treated core, formed core, and activated joint, followed by tuning, packaging, and delivery.

## Possible Strategies
Leverage pre-supplied core and joint outputs to minimize processing steps. Follow the sequence: assemble_unit → shape_joint → calibrate_bench → tune_unit → package_unit → deliver.

## Retrieved Lessons
- **product-assembly-workflow-pattern**: Structured workflow for sequential tool-based processing.
- **dependency-w10-r08**: Valid sequence includes form_core (already present), shape_joint, assemble_unit, calibrate_bench, tune_unit, package_unit, deliver.
- **dependency-w10-r10**: Utilize pre-supplied treated core, shaped joint, and activated joint.

## Execution Checklist
1. **Assemble Unit**: Run `assemble_unit` using the formed core (from starting stock) and activated joint (from starting stock).
2. **Shape Joint**: Run `shape_joint` using the activated joint (from starting stock).
3. **Calibrate Bench**: Run `calibrate_bench` to produce the calibrated fixture output.
4. **Tune Unit**: Run `tune_unit` to achieve the tuning-station output.
5. **Package Unit**: Run `package_unit` to generate the packaging-station output.
6. **Deliver**: Submit the fully assembled product via `deliver` when all required outputs are present.

## Cautions
- Ensure all steps are completed in order to avoid irreversible failures.
- Verify that all required outputs (assemble_unit, shape_joint, calibrate_bench, tune_unit, package_unit) are present before submission.
- Do not skip steps like `shape_joint` or `calibrate_bench` unless explicitly confirmed as unnecessary by the environment.
- Monitor work units and remaining calls to avoid exceeding limits.
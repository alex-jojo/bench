# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute core formation, joint shaping, assembly, and validation in sequence to produce and deliver a qualified product.

## Possible Strategies
1. **Prerequisite Validation**: Ensure all starting stock and intermediate outputs meet acceptance criteria.
2. **Sequential Processing**: Perform calibrate_bench → treat_core → form_core → activate_joint → shape_joint → assemble_unit in order.
3. **Intermediate Inspection**: Confirm each processed output is available and valid via `inspect` before proceeding.
4. **Final Submission**: Validate all required outputs are present and meet acceptance rules before using `deliver`.

## Retrieved Lessons
- **product-assembly-workflow-with-prerequisite-validation**: Ensure sequential processing and validation of prerequisites.
- **sequential-assembly-validation-workflow**: Validate outputs at each step before proceeding.
- **dependency-w03-r02**: `form_core` requires `treat_core` from starting stock.
- **dependency-w03-r01**: `treat_core` is the sole path to `output:treat_core`.

## Execution Checklist
1. **Calibrate Bench**: Run `calibrate_bench` to produce `output:calibrate_bench`.
2. **Treat Core**: Run `treat_core` to produce `output:treat_core`.
3. **Form Core**: Run `form_core` (requires `output:treat_core`) to produce `output:form_core`.
4. **Activate Joint**: Run `activate_joint` (requires `output:form_core`) to produce `output:activate_joint`.
5. **Shape Joint**: Run `shape_joint` (requires `output:activate_joint`) to produce `output:shape_joint`.
6. **Assemble Unit**: Run `assemble_unit` (requires `output:shape_joint`) to produce `output:assemble_unit`.
7. **Inspect**: Use `inspect` to confirm all outputs are available and valid.
8. **Deliver**: Submit the product via `deliver` when all outputs meet acceptance criteria.

## Cautions
- **Single-Use Processing**: Repeating completed operations or missing prerequisites permanently scraps the workpiece.
- **Order Dependency**: Follow the exact sequence to avoid irreversible failure.
- **Resource Management**: Track work units (start with 24) and avoid redundant steps.
- **Inspection Validation**: Always use `inspect` to verify intermediate outputs before proceeding.
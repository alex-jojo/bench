# Sequential Product Delivery Pipeline

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A standardized process pattern for product delivery, emphasizing sequential processing with prerequisite dependencies and final submission via legal tools.

## Possible Strategies
Start with pre-existing formed/treated core, sequence joint processing, assemble unit, tune, package, then deliver.

## Retrieved Lessons
- **sequential-product-delivery-pipeline** (dependency-w11-r02): Direct execution of `form_core` when input is available, with inspection as verification.
- **dependency-w11-r08**: Validated sequence of shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit → deliver.
- **dependency-w11-r01**: `treat_core` is the sole path to `output:treat_core`, with `finish_work_order` as submission.

## Execution Checklist
1. **Shape Joint**: Run `shape_joint` to produce shaped joint (requires treated core from starting stock).
2. **Assemble Unit**: Run `assemble_unit` to produce assembly-station output (uses formed core from starting stock and shaped joint).
3. **Tune Unit**: Run `tune_unit` to produce tuning-station output.
4. **Package Unit**: Run `package_unit` to produce packaging-station output.
5. **Deliver Product**: Use `deliver` to submit the product for delivery acceptance.

## Cautions
- **Order Dependency**: Steps must follow exact sequence (shape_joint → assemble_unit → tune_unit → package_unit → deliver). Skipping or reordering invalidates the workflow.
- **Single-Use Processing**: Repeating completed operations (e.g., reusing `assemble_unit`) scraps the workpiece.
- **Resource Constraints**: Ensure sufficient work units (24 available) and calls (32 remaining) for all steps.
- **Submission Rules**: Use `deliver` only when all required outputs (`assemble_unit`, `package_unit`, etc.) are confirmed in `available_outputs`.

Current observations and environment feedback always override this skill.
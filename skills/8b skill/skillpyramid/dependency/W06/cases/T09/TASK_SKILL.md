# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver one qualified product by executing core formation, joint shaping, assembly, calibration, tuning, packaging, and final delivery in sequence.

## Possible Strategies
1. Execute core formation (`form_core`) and core treatment (`treat_core`) first to establish foundational components.
2. Shape the joint (`shape_joint`) and activate it (`activate_joint`) to prepare the joint assembly.
3. Assemble the unit (`assemble_unit`) using the formed core and shaped joint.
4. Calibrate the bench (`calibrate_bench`) to ensure precision before tuning the unit (`tune_unit`).
5. Package the completed unit (`package_unit`) to meet delivery requirements.
6. Submit the product for delivery using the `deliver` tool once all outputs are available.

## Retrieved Lessons
- **Sequential Dependencies**: `form_core` and `shape_joint` must precede `assemble_unit` (dependency-w06-r09). `calibrate_bench` and `assemble_unit` are prerequisites for `tune_unit` (dependency-w06-r10). `package_unit` requires all prior steps (dependency-w06-r18).
- **Direct Execution**: Use direct tool execution for each step when prerequisites are met (dependency-w06-r03, dependency-w06-r17).
- **Final Submission**: `deliver` requires all outputs (`activate_joint`, `form_core`, `shape_joint`, `assemble_unit`, `treat_core`, `tune_unit`, `package_unit`) to be available (dependency-w06-r09).

## Execution Checklist
1. **Form Core**: Execute `form_core` to produce `output:form_core` (consumes 1 work unit, 1 call).
2. **Treat Core**: Execute `treat_core` to produce `output:treat_core` (consumes 1 work unit, 1 call).
3. **Shape Joint**: Execute `shape_joint` to produce `output:shape_joint` (consumes 1 work unit, 1 call).
4. **Activate Joint**: Execute `activate_joint` to produce `output:activate_joint` (consumes 1 work unit, 1 call).
5. **Assemble Unit**: Execute `assemble_unit` to produce `output:assemble_unit` (consumes 1 work unit, 1 call).
6. **Calibrate Bench**: Execute `calibrate_bench` to produce `output:calibrate_bench` (consumes 1 work unit, 1 call).
7. **Tune Unit**: Execute `tune_unit` to produce `output:tune_unit` (consumes 1 work unit, 1 call).
8. **Package Unit**: Execute `package_unit` to produce `output:package_unit` (consumes 1 work unit, 1 call).
9. **Deliver**: Execute `deliver` to submit the product for delivery (0 work units, 0 calls).

## Cautions
- **Order Sensitivity**: Skipping steps like `calibrate_bench` or `tune_unit` will prevent successful delivery (dependency-w06-r09).
- **Resource Limits**: Monitor remaining work units (24) and calls (32) to avoid exceeding limits.
- **No Repeats**: Reusing completed operations scraps the workpiece (dependency-w06-r09).
- **Final Verification**: Use `inspect` to confirm all required outputs are available before submitting via `deliver`.
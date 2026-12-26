# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A high-level plan for orchestrating sequential tool-based processing to produce a qualified product through defined workflow stages, ensuring all required outputs are generated before delivery.

## Possible Strategies
Follow the sequence of core preparation, forming, assembly, joint shaping, calibration, tuning, and packaging to meet the product delivery target.

## Retrieved Lessons
- **product-assembly-workflow-pattern**: Structured sequence of tool usage for manufacturing qualified products.
- **dependency-w10-r09**: Targeted product delivery requires specific tool order and pre-existing outputs.
- **dependency-w10-r06**: Required outputs must be validated before submission.

## Execution Checklist
1. **Activate Joint**: Run `activate_joint` to produce `output:activate_joint` (required for joint shaping).
2. **Shape Joint**: Execute `shape_joint` using the activated joint output.
3. **Treat Core**: Apply `treat_core` to generate `output:treat_core` (required for core forming).
4. **Form Core**: Use `form_core` with the treated core to create `output:form_core`.
5. **Assemble Unit**: Run `assemble_unit` to produce `output:assemble_unit`.
6. **Calibrate Bench**: Perform `calibrate_bench` to generate `output:calibrate_bench`.
7. **Tune Unit**: Execute `tune_unit` to achieve `output:tune_unit`.
8. **Package Unit**: Run `package_unit` to produce `output:package_unit`.
9. **Deliver**: Submit the fully assembled product via `deliver` when all required outputs are present.

## Cautions
- Ensure all prerequisite outputs are available before proceeding to the next step.
- Manage work units carefully to avoid exceeding limits.
- Verify that all required outputs are present in `available_outputs` before submission.
- If any step fails, the workpiece is permanently scrapped, and the order ends.
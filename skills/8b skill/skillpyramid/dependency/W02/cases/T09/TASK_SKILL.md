# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver a qualified product by executing core formation, joint shaping, assembly, tuning, packaging, and final delivery while managing resources and verifying intermediate outputs.

## Possible Strategies
1. **Core Preparation**: Form and treat the core using `form_core` and `treat_core` (starting stock includes raw materials for these steps).
2. **Joint Processing**: Shape and activate the joint using `shape_joint` and `activate_joint`.
3. **Assembly and Tuning**: Assemble the unit with `assemble_unit` and tune it with `tune_unit`.
4. **Packaging**: Package the unit using `package_unit`.
5. **Final Delivery**: Submit the completed product using `deliver` after verifying all required outputs.

## Retrieved Lessons
- **Dependency Chains**: Use sequential processing as outlined in dependency-w02-r09 and dependency-w02-r10 to ensure all prerequisites are met before proceeding.
- **Resource Management**: Monitor work units and remaining calls to avoid exceeding limits during processing.
- **Inspection**: Use `inspect` to confirm availability of outputs and remaining resources at critical decision points.

## Execution Checklist
1. **Form Core**: Execute `form_core` to produce `output:form_core`.
2. **Treat Core**: Execute `treat_core` to produce `output:treat_core` (starting stock includes raw materials).
3. **Shape Joint**: Execute `shape_joint` to produce `output:shape_joint`.
4. **Activate Joint**: Execute `activate_joint` to produce `output:activate_joint`.
5. **Assemble Unit**: Execute `assemble_unit` to produce `output:assemble_unit` (requires `output:form_core` and `output:shape_joint`).
6. **Tune Unit**: Execute `tune_unit` to produce `output:tune_unit`.
7. **Package Unit**: Execute `package_unit` to produce `output:package_unit` (requires `output:assemble_unit` and `output:tune_unit`).
8. **Inspect**: Use `inspect` to verify all outputs are available and resources are sufficient.
9. **Deliver**: Execute `deliver` to submit the product for delivery (requires all outputs and `output:treat_core` from starting stock).

## Cautions
- **Resource Constraints**: Ensure sufficient work units (24 available) and calls (32 remaining) to complete all steps.
- **Prerequisite Dependencies**: Verify all required outputs are available before executing subsequent steps.
- **No Repeats**: Avoid repeating operations or using missing prerequisites to prevent workpiece scrap.
- **Inspection Required**: Always inspect before delivery to confirm completeness and resource status.
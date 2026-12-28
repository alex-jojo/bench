# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute a structured sequence of operations to produce and deliver a qualified product, ensuring all required outputs are generated and accepted.

## Possible Strategies
Follow the dependency chain starting with core formation and joint shaping, progressing through assembly and packaging, ending with delivery. Ensure all prerequisite outputs are generated before proceeding.

## Retrieved Lessons
- **product-processing-workflow**: Sequential tool usage for core and joint preparation.
- **sequential-product-validation-workflow**: Dependency chains for irreversible processing steps.
- **dependency-w04-r10**: Qualified product delivery using pre-supplied outputs where applicable.

## Execution Checklist
1. **Calibrate bench** - Run `calibrate_bench` to produce `output:calibrate_bench`.
2. **Form core** - Run `form_core` to generate `output:form_core`.
3. **Treat core** - Run `treat_core` to produce `output:treat_core`.
4. **Shape joint** - Run `shape_joint` to generate `output:shape_joint`.
5. **Activate joint** - Run `activate_joint` to produce `output:activate_joint`.
6. **Assemble unit** - Run `assemble_unit` to combine core and joint components.
7. **Tune unit** - Run `tune_unit` using the calibrated fixture.
8. **Package unit** - Run `package_unit` to finalize product packaging.
9. **Deliver** - Submit the product via `deliver` after verifying all outputs.

## Cautions
- Ensure all prerequisite outputs are generated before proceeding to avoid workflow failure.
- Monitor work units to avoid resource exhaustion.
- If any step fails, the workflow is permanently scrapped. Reuse available outputs where possible.
- Do not skip steps unless explicitly allowed by pre-supplied outputs (e.g., `tune_unit` if pre-present).
# Product-Solis Creation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Create a qualified product-solis by executing core preparation, joint processing, unit assembly, and final packaging steps in sequence.

## Possible Strategies
1. **Core Preparation**: Execute `form_core` to generate the required `output:form_core` since `output:treat_core` is already available in starting stock.
2. **Joint Processing**: Run `activate_joint` and `shape_joint` to create functional joints.
3. **Unit Assembly**: Assemble components using `assemble_unit` with calibrated fixtures.
4. **Final Packaging**: Package the completed unit using `package_unit`.
5. **Delivery Submission**: Use `finish_work_order` to submit the product when all required outputs are present.

## Retrieved Lessons
- **product-creation-pattern**: Follow sequential core processing, joint shaping, assembly, and packaging steps.
- **dependency-w03-r02**: `form_core` is required when `output:treat_core` is pre-supplied.
- **dependency-w03-r07**: `tune_unit` can be applied directly without prior calibration steps.
- **dependency-w03-r08**: Pre-existing `treated_core` and `calibrated_fixture` eliminate the need for reprocessing.

## Execution Checklist
1. **Form Core**: Run `form_core` to produce `output:form_core` (requires 1 work unit).
2. **Activate Joint**: Execute `activate_joint` to generate `output:activate_joint` (requires 1 work unit).
3. **Shape Joint**: Run `shape_joint` to create `output:shape_joint` (requires 1 work unit).
4. **Assemble Unit**: Use `assemble_unit` to produce `output:assemble_unit` (requires 1 work unit).
5. **Tune Unit**: Apply `tune_unit` to generate `output:tune_unit` (requires 1 work unit).
6. **Package Unit**: Run `package_unit` to create `output:package_unit` (requires 1 work unit).
7. **Submit Product**: Use `finish_work_order` to deliver the completed product-solis.

## Cautions
- Ensure all steps are performed in sequence; skipping or reordering steps may fail acceptance criteria.
- Monitor work units (start with 24) and avoid exceeding limits (each processing step costs 1 unit).
- Verify that `output:form_core` is generated before proceeding to joint processing.
- Do not reuse completed operations; repeating them scraps the workpiece.
- Use `inspect` to confirm intermediate outputs if uncertainty arises.
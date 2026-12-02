# Product-Luma Core and Joint Processing Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce a qualified product-luma by sequentially processing the treated core, shaping and activating joints, assembling the unit, tuning, packaging, and submitting for acceptance.

## Possible Strategies
1. **Core Formation**: Since the treated core is already present but form_core is not explicitly mentioned in starting_stock, perform `form_core` to ensure complete core preparation.
2. **Joint Processing**: Execute `shape_joint` and `activate_joint` to prepare the joint for assembly.
3. **Assembly and Tuning**: Use `assemble_unit` and `tune_unit` to construct and refine the product.
4. **Packaging**: Finalize the product with `package_unit` before submission.
5. **Submission**: Use `finish_work_order` to submit the completed product-luma.

## Retrieved Lessons
- **Core Preparation**: `form_core` must be executed before joint processing (from dependency-w04-r05).
- **Joint Sequence**: `shape_joint` → `activate_joint` is required for product-luma (from dependency-w04-r04).
- **Packaging Dependency**: `package_unit` is a final step for product delivery (from dependency-w04-r16).
- **Submission Requirements**: All outputs must be available for `finish_work_order` (from dependency-w04-r20).

## Execution Checklist
1. **Form Core**: Execute `form_core` to produce `output:form_core` (cost: 1 work unit).
2. **Shape Joint**: Run `shape_joint` using the formed core (cost: 1 work unit).
3. **Activate Joint**: Activate the shaped joint to produce `output:activate_joint` (cost: 1 work unit).
4. **Assemble Unit**: Assemble the unit using the activated joint (cost: 1 work unit).
5. **Tune Unit**: Tune the assembled unit for quality (cost: 1 work unit).
6. **Package Unit**: Package the tuned unit (cost: 1 work unit).
7. **Submit**: Use `finish_work_order` to submit the product-luma (cost: 0 work units).

## Cautions
- **Resource Limits**: Ensure remaining work units (24) are sufficient for all steps (6 steps × 1 unit = 6 units used, leaving 18).
- **Prerequisite Checks**: Confirm `inspect` reports all outputs (`form_core`, `shape_joint`, `activate_joint`, `assemble_unit`, `tune_unit`, `package_unit`) before submission.
- **No Redundancy**: Avoid repeating steps or omitting required outputs, as this may trigger irreversible failure.
- **Submission Validity**: Only use `finish_work_order` when all required outputs are confirmed via `inspect`.

Current observations and environment feedback always override this skill.
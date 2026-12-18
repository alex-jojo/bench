# Product-Luma Assembly Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified product-luma by sequentially preparing core and joint components, assembling the unit, tuning, packaging, and submitting for acceptance.

## Possible Strategies
1. **Core Preparation**: Use the pre-existing treated core to produce the formed core directly.
2. **Joint Activation**: Activate the joint using the joint-activation station.
3. **Joint Shaping**: Shape the joint after activation.
4. **Unit Assembly**: Assemble the unit using the core and shaped joint.
5. **Tuning and Packaging**: Tune the assembled unit and package it for final submission.

## Retrieved Lessons
- **Core Formation**: If `treat_core` is present in starting stock, `form_core` can be applied directly (dependency-w03-r02).
- **Joint Sequence**: `activate_joint` → `shape_joint` → `assemble_unit` must be completed in order (dependency-w03-r10).
- **Submission**: Use `finish_work_order` after completing all required outputs (dependency-w03-r05).

## Execution Checklist
1. **Verify Treated Core**: Confirm `treat_core` is available from starting stock.
2. **Form Core**: Run `form_core` to produce `output:form_core` (prerequisite for joint steps).
3. **Activate Joint**: Run `activate_joint` to produce `output:activate_joint`.
4. **Shape Joint**: Run `shape_joint` to produce `output:shape_joint` (requires `activate_joint`).
5. **Assemble Unit**: Run `assemble_unit` using `form_core` and `shape_joint` outputs.
6. **Tune Unit**: Run `tune_unit` to ensure quality (prerequisite for packaging).
7. **Package Unit**: Run `package_unit` to prepare the final product.
8. **Submit**: Use `finish_work_order` to submit the completed product-luma.

## Cautions
- **Prerequisite Checks**: Missing prerequisites (e.g., `treat_core` for `form_core`) will permanently scrap the workpiece.
- **Work Unit Limits**: Ensure sufficient work units (24 available) for all steps; each processing step costs 1 unit.
- **Submission Validity**: Only use `finish_work_order` after completing all required outputs (`assemble_unit`, `tune_unit`, `package_unit`).

Current observations and environment feedback always override this skill.
# Product-Solis Creation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A multi-stage manufacturing process to produce a qualified product-solis by sequentially executing core preparation, joint processing, unit assembly, and final packaging steps.

## Possible Strategies
Follow the core-preparation → joint-processing → unit-assembly → packaging sequence, ensuring all required outputs are generated in order. Use `inspect` to verify intermediate states and `finish_work_order` for submission.

## Retrieved Lessons
- **product-creation-pattern**: Core preparation (treat_core, form_core), joint processing (shape_joint, activate_joint), assembly (assemble_unit), and packaging (package_unit) are required in sequence.
- **dependency-w03-r02**: `form_core` is needed when `treat_core` is available, but since starting stock has no prior processing, both `form_core` and `treat_core` must be executed.
- **dependency-w03-r07**: Direct execution of `tune_unit` is possible, but this skill focuses on product-solis requirements.

## Execution Checklist
1. **Form Core**: Execute `form_core` to generate `output:form_core` (requires 1 work unit).
2. **Treat Core**: Execute `treat_core` to generate `output:treat_core` (requires 1 work unit).
3. **Shape Joint**: Execute `shape_joint` to generate `output:shape_joint` (requires 1 work unit).
4. **Activate Joint**: Execute `activate_joint` to generate `output:activate_joint` (requires 1 work unit).
5. **Assemble Unit**: Execute `assemble_unit` to generate `output:assemble_unit` (requires 1 work unit).
6. **Package Unit**: Execute `package_unit` to generate `output:package_unit` (requires 1 work unit).
7. **Submit**: Use `finish_work_order` to submit the completed product-solis when all outputs are available.

## Cautions
- Single-use processing steps: Repeating completed operations scraps the workpiece.
- Resource constraints: 24 work units are available; 6 steps (form_core, treat_core, shape_joint, activate_joint, assemble_unit, package_unit) require 6 work units.
- Prerequisite ordering: All steps must be completed in sequence; missing outputs prevent progress.
- Inspection: Use `inspect` to verify intermediate outputs before proceeding.
- Submission: Only use `finish_work_order` when all required outputs (`output:form_core`, `output:treat_core`, `output:shape_joint`, `output:activate_joint`, `output:assemble_unit`, `output:package_unit`) are present.
# Product Delivery Sequential Pipeline

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Orchestrate sequential tool-based processing to produce and deliver a qualified product, leveraging pre-existing core components and required processing steps.

## Possible Strategies
1. **Start with pre-existing components**: Use `form_core` (already present) and `treat_core` (already present) as starting points.
2. **Execute required processing steps in order**: Assemble unit, activate joint, shape joint, tune unit, package unit, and deliver.
3. **Verify outputs at each step**: Use `inspect` to confirm availability of required outputs before proceeding.
4. **Submit when complete**: Use `deliver` once all acceptance criteria are met.

## Retrieved Lessons
- **Sequential Processing**: Follow the order of `assemble_unit → activate_joint → shape_joint → tune_unit → package_unit` to ensure dependencies are met.
- **Pre-existing Components**: Leverage `form_core` and `treat_core` to avoid redundant processing.
- **Acceptance Rules**: Ensure all outputs (`assemble_unit`, `shape_joint`, `tune_unit`, `package_unit`) are present before submission.

## Execution Checklist
1. **Assemble Unit**: Run `assemble_unit` to combine pre-existing `form_core` into the assembly.
2. **Activate Joint**: Run `activate_joint` using `treat_core` to prepare the joint.
3. **Shape Joint**: Run `shape_joint` to finalize the joint after activation.
4. **Tune Unit**: Run `tune_unit` to adjust the assembled unit.
5. **Package Unit**: Run `package_unit` to prepare the final product for delivery.
6. **Deliver**: Use `deliver` to submit the packaged unit for acceptance once all outputs are confirmed.

## Cautions
- **No Redundant Steps**: Skip any steps already completed (e.g., `form_core` and `treat_core` are pre-existing).
- **Work Unit Management**: Ensure sufficient work units (24 available) for all required steps.
- **Prerequisite Checks**: Verify each step’s inputs are available before executing.
- **Inspection**: Use `inspect` after each step to confirm outputs and avoid invalid dependencies.
- **Submission**: Only use `deliver` when all acceptance criteria are met, as premature submission may fail.

Current observations and environment feedback always override this skill.
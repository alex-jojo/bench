# Product Delivery Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute a structured, stepwise processing workflow to produce and deliver a qualified product, ensuring each operation's output is required for subsequent steps and final submission.

## Possible Strategies
1. **Sequential Processing**: Apply tools in the order of their dependencies to generate required outputs.
2. **Resource Management**: Monitor work units and release candidates to avoid over-consumption.
3. **Final Submission**: Use the `deliver` tool only when all required outputs are met.

## Retrieved Lessons
- **sequential-processing-for-product-delivery**: Emphasizes stepwise workflow with output dependencies.
- **dependency-w12-r05**: Confirms the necessity of `form_core`, `assemble_unit`, `activate_joint`, `shape_joint`, and `tune_unit` in sequence.
- **dependency-w12-r06**: Highlights resource constraints and the importance of prerequisite outputs.

## Execution Checklist
1. **Form Core**: Run `form_core` to produce `output:form_core` (required for assembly).
2. **Treat Core**: Run `treat_core` to produce `output:treat_core` (pre-supplied or generated).
3. **Activate Joint**: Run `activate_joint` to produce `output:activate_joint` (required for shaping).
4. **Shape Joint**: Run `shape_joint` using `output:activate_joint` (produces `output:shape_joint`).
5. **Assemble Unit**: Run `assemble_unit` with `output:form_core` and `output:treat_core` (produces `output:assemble_unit`).
6. **Package Unit**: Run `package_unit` to prepare the assembled product for delivery.
7. **Deliver**: Use `deliver` to submit the completed product when all outputs are validated.

## Cautions
- **Prerequisite Checks**: Ensure all required outputs are available before proceeding to the next step.
- **Work Unit Limits**: Monitor remaining work units to avoid irreversible failures.
- **Order Dependency**: Reordering steps may cause missing prerequisites, invalidating the workpiece.
- **Resource Constraints**: Use `release_candidates` and `base_worksheets` efficiently to meet processing demands.
- **Final Submission**: Only use `deliver` when all acceptance criteria are met, as premature submission may fail.
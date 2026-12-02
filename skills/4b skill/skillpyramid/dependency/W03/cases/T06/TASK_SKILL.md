# Product Delivery Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute a manufacturing workflow to produce and deliver a qualified product using pre-existing components and required processing steps.

## Possible Strategies
1. **Joint Shaping**: Use the `shape_joint` tool to process the joint, leveraging the pre-existing `tune_unit` output.
2. **Unit Assembly**: Assemble the components using the `assemble_unit` tool with the calibrated fixture.
3. **Final Packaging**: Package the completed unit using the `package_unit` tool.
4. **Delivery Submission**: Submit the product via the `deliver` tool when all required outputs are met.

## Retrieved Lessons
- **product-creation-pattern**: Core processing (treat_core, form_core) and joint shaping (shape_joint) are critical steps in manufacturing workflows.
- **dependency-w03-r08**: Pre-existing `treated_core` and `tuned_unit` allow skipping redundant steps, but `assemble_unit` and `package_unit` are still required.
- **dependency-w03-r09**: The sequence of `shape_joint`, `assemble_unit`, and `package_unit` ensures product qualification.

## Execution Checklist
1. **Shape Joint**: Run `shape_joint` to process the joint. This step is required to meet product acceptance criteria.
2. **Assemble Unit**: Execute `assemble_unit` using the calibrated fixture and pre-existing `treated_core`.
3. **Package Unit**: Use `package_unit` to finalize the product packaging.
4. **Deliver**: Submit the completed product via `deliver` once all required outputs are generated.

## Cautions
- Avoid redundant processing on already-supplied outputs (e.g., `treated_core`).
- Ensure `shape_joint` is performed before assembly to meet joint requirements.
- Verify that all required outputs (`assemble_unit`, `package_unit`, `shape_joint`) are present before submission.
- Resource constraints (work units, calls) must be respected to avoid scrapping the workpiece.

Current observations and environment feedback always override this skill.
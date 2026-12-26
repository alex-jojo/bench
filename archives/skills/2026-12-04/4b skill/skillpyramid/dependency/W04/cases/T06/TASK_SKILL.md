# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified product using pre-existing outputs and execute required processing steps to meet delivery acceptance criteria.

## Possible Strategies
1. Use pre-existing outputs (treated core, calibrated fixture, tuning-station output) as prerequisites.
2. Execute sequential processing steps: activate_joint → shape_joint → assemble_unit → package_unit.
3. Submit the final product via the deliver tool after confirming all required outputs are available.

## Retrieved Lessons
- **Sequential Toolchain Execution**: Follow the order of processing steps to ensure dependencies are met (e.g., activate_joint before shape_joint).
- **Pre-Existing Stock Utilization**: Leverage starting stock outputs (treated core, calibrated fixture) to avoid redundant processing.
- **Minimal Step Execution**: Only perform necessary tools (activate_joint, shape_joint, assemble_unit, package_unit) to meet delivery requirements.

## Execution Checklist
1. **Check Prerequisites**: Confirm treated core and calibrated fixture are available (already present in starting stock).
2. **Activate Joint**: Run `activate_joint` to produce `output:activate_joint`.
3. **Shape Joint**: Run `shape_joint` using the activated joint output.
4. **Assemble Unit**: Run `assemble_unit` using the shaped joint output.
5. **Package Unit**: Run `package_unit` using the assembled unit output.
6. **Deliver Product**: Use `deliver` to submit the product for acceptance once all required outputs are confirmed.

## Cautions
- Ensure no missing prerequisites (e.g., activated joint before shaping).
- Avoid repeating completed operations to prevent workpiece scrapping.
- Monitor work units and remaining calls to optimize resource usage.
- Verify all required outputs (`package_unit`, `tune_unit`, `assemble_unit`, `shape_joint`, `activate_joint`) are present before submission.

Current observations and environment feedback always override this skill.
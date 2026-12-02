# Product-Luma Assembly and Tuning Pipeline

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A structured workflow for producing a qualified product-luma by sequentially assembling, tuning, and packaging components using pre-existing starting stock and required tools.

## Possible Strategies
1. **Confirm Starting Stock**: Verify pre-existing outputs (treated core, activated joint, formed core) are available.
2. **Shape Joint**: Use the activated joint to produce a shaped joint.
3. **Calibrate Bench**: Use the formed core to produce a calibrated fixture.
4. **Assemble Unit**: Combine shaped joint and formed core into an assembled unit.
5. **Tune Unit**: Process the assembled unit to produce a tuned unit.
6. **Package Unit**: Package the tuned unit into a finished product.
7. **Submit for Acceptance**: Use `finish_work_order` to complete the work order.

## Retrieved Lessons
- **Sequential Tool-Based Validation**: Follow the order of `shape_joint` → `calibrate_bench` → `assemble_unit` → `tune_unit` → `package_unit` to ensure dependencies are met.
- **Output Validation**: Ensure all required outputs (`assemble_unit`, `tune_unit`, `package_unit`) are present in `available_outputs`.
- **Resource Management**: Use available work units (24) and avoid redundant steps to minimize calls.

## Execution Checklist
1. **Shape Joint**: Run `shape_joint` to produce a shaped joint (requires activated joint from starting stock).
2. **Calibrate Bench**: Run `calibrate_bench` to produce a calibrated fixture (requires formed core from starting stock).
3. **Assemble Unit**: Run `assemble_unit` to combine shaped joint and formed core into an assembled unit.
4. **Tune Unit**: Run `tune_unit` to process the assembled unit.
5. **Package Unit**: Run `package_unit` to package the tuned unit.
6. **Submit**: Use `finish_work_order` to submit the finished product for acceptance.

## Cautions
- **Order Dependency**: Steps must be executed in the specified sequence to avoid invalid dependencies (e.g., `form_core` is pre-existing but `shape_joint` is required).
- **Redundancy**: Do not repeat completed operations (e.g., `activate_joint` is already present, so no need to re-run).
- **Resource Constraints**: Monitor work units and calls to ensure completion within limits.
- **Submission**: Only use `finish_work_order` when all required outputs are confirmed in `available_outputs`.

Current observations and environment feedback always override this skill.
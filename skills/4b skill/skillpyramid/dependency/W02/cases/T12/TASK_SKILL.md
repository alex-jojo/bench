# Product-Luma Assembly and Packaging Pipeline

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A structured workflow for producing a qualified product-luma by assembling, shaping, tuning, and packaging components in sequence.

## Possible Strategies
1. **Shape the joint** using the activated joint (already present in starting stock).
2. **Assemble the unit** using the formed core (already present) and activated joint.
3. **Tune the unit** to finalize adjustments.
4. **Package the unit** for delivery.
5. **Submit** the completed product via `finish_work_order`.

## Retrieved Lessons
- **Sequential Processing**: Follow the order of `shape_joint` → `assemble_unit` → `tune_unit` → `package_unit` to ensure dependencies are met.
- **Required Outputs**: Ensure `shape_joint`, `assemble_unit`, and `package_unit` are generated. The calibrated fixture is already present, so `calibrate_bench` is not required.
- **Resource Efficiency**: Use minimal work units (1 per step) and avoid redundant operations.

## Execution Checklist
1. **Shape the joint**: Run `shape_joint` to generate the shaped joint output.
2. **Assemble the unit**: Run `assemble_unit` to generate the assembled unit output using the formed core and activated joint.
3. **Tune the unit**: Run `tune_unit` to generate the tuned unit output.
4. **Package the unit**: Run `package_unit` to generate the packaged unit output.
5. **Submit**: Use `finish_work_order` to submit the product for acceptance once all required outputs are confirmed.

## Cautions
- Do not repeat processing steps (e.g., re-run `shape_joint` after it has been completed).
- Ensure all prerequisites (e.g., `form_core`, `activate_joint`) are available before proceeding.
- The calibrated fixture is already present, so `calibrate_bench` is not required.
- Inspect available_outputs after each step to verify progress and avoid missing required outputs.

Current observations and environment feedback always override this skill.
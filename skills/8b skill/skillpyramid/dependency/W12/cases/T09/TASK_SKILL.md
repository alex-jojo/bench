# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute sequential processing to produce and deliver a qualified product by completing all required tool operations in the correct order, managing work units and calls efficiently.

## Possible Strategies
1. **Core Formation and Treatment**: Use `form_core` and `treat_core` to create the core components.
2. **Joint and Fixture Preparation**: Shape the joint and calibrate the bench to ensure compatibility.
3. **Assembly and Tuning**: Assemble the unit and tune it to meet quality standards.
4. **Packaging and Delivery**: Package the final product and submit it for delivery.

## Retrieved Lessons
- **Direct Tool Application**: Use tools directly when inputs are available (e.g., `form_core` when `treated_core` is present).
- **Sequential Processing**: Follow the order `form_core → treat_core → assemble_unit → shape_joint → calibrate_bench → tune_unit → package_unit → deliver` to ensure all prerequisites are met.
- **Resource Management**: Monitor work units and calls to avoid premature exhaustion.

## Execution Checklist
1. **Form Core**: Execute `form_core` to produce the formed core. Requires `treated_core` from starting stock.
2. **Treat Core**: Run `treat_core` to treat the core. Requires `formed_core` from previous step.
3. **Assemble Unit**: Use `assemble_unit` to assemble the unit. Requires `formed_core` and `treated_core`.
4. **Shape Joint**: Run `shape_joint` to shape the joint. Requires `activated_joint` from starting stock.
5. **Calibrate Bench**: Execute `calibrate_bench` to calibrate the fixture. No additional inputs required.
6. **Tune Unit**: Use `tune_unit` to tune the unit. Requires all prior outputs (`assemble_unit`, `shape_joint`, `form_core`, `treat_core`, `activate_joint`).
7. **Package Unit**: Run `package_unit` to package the final product. Requires tuned unit from previous step.
8. **Deliver**: Submit the product using `deliver` once all outputs are available.

## Cautions
- **Prerequisite Checks**: Ensure all required inputs are available before executing each tool.
- **Resource Limits**: Monitor remaining work units (24 available) and calls (32 remaining) to avoid failure.
- **Submission Validation**: Confirm all outputs are present in `available_outputs` before using `deliver`.
- **Error Handling**: If a tool fails due to missing prerequisites, restart from the last confirmed step.

Current observations and environment feedback always override this skill.
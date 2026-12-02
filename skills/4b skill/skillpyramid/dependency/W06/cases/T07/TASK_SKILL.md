# Assemble, Tune, and Package Product-Vela

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble, tune, and package a product-vela using pre-existing treated core, formed core, and activated joint components through sequential processing.

## Possible Strategies
1. **Shape the joint** using the activated joint (already available in starting stock).
2. **Assemble the unit** using the formed core and shaped joint.
3. **Calibrate the bench** as a required step for qualification.
4. **Tune the unit** to finalize product readiness.
5. **Package the product** for delivery.
6. **Submit** the completed product via `finish_work_order`.

## Retrieved Lessons
- **Sequential-core-processing-workflow-for-qualified-product-assembly**: Requires fixed sequence of core-processing steps (treat_core → form_core → shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit).
- **dependency-w06-r08**: Confirms calibrate_bench is explicitly required, even though not in starting stock.
- **dependency-w06-r04**: Shows shape_joint can be directly applied to activated_joint without intermediate steps.

## Execution Checklist
- **shape_joint**: Run the joint-shaping station to produce shaped_joint (requires activated_joint from starting stock).
- **assemble_unit**: Run the assembly station to produce assemble_unit (requires form_core, shape_joint, activated_joint).
- **calibrate_bench**: Run fixture calibration to produce calibrated_fixture (required for qualification).
- **tune_unit**: Run the tuning station to produce tune_unit.
- **package_unit**: Run the packaging station to produce package_unit.
- **finish_work_order**: Submit the completed product-vela for acceptance.

## Cautions
- **Single-use processing**: Repeating completed operations scraps the workpiece. Ensure all steps are executed in sequence.
- **Required outputs**: All outputs (treat_core, form_core, shape_joint, assemble_unit, calibrate_bench, tune_unit, package_unit) must be present for delivery.
- **Resource constraints**: Work units and calls are limited; optimize steps to avoid exceeding limits.
- **Starting stock**: Only use pre-existing components (treated_core, formed_core, activated_joint) and avoid redundant processing.

Current observations and environment feedback always override this skill.
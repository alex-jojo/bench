# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver a qualified product by sequentially executing core processing steps using available materials, validating outputs through inspection, and submitting for delivery.

## Possible Strategies
1. Execute shape_joint to generate shaped_joint from starting_stock
2. Assemble_unit using formed_core (already present) and shaped_joint
3. Calibrate_bench before tune_unit to ensure fixture readiness
4. Tune_unit using calibrated fixture
5. Package_unit with assembled unit and tuned unit
6. Validate all required outputs via inspection
7. Submit for delivery using the deliver tool

## Retrieved Lessons
- Leverage pre-existing treated_core and formed_core from starting_stock
- Maintain calibrate_bench → tune_unit sequence for fixture readiness
- Validate all required outputs before submission to avoid rejection
- Avoid redundant operations like form_core when formed_core is already present

## Execution Checklist
1. **shape_joint**: Run joint-shaping station to produce shaped_joint (requires no inputs)
2. **assemble_unit**: Run assembly station to produce assemble_unit (requires formed_core and shaped_joint)
3. **calibrate_bench**: Run fixture calibration to produce calibrate_bench (required prerequisite for tune_unit)
4. **tune_unit**: Run tuning station to produce tune_unit (requires calibrate_bench)
5. **package_unit**: Run packaging station to produce package_unit (requires assemble_unit and tune_unit)
6. **inspect**: Verify all outputs (shaped_joint, assemble_unit, calibrate_bench, tune_unit, package_unit) are in available_outputs
7. **deliver**: Submit product for delivery acceptance

## Cautions
- Missing any intermediate output will scrap the workpiece
- Ensure calibrate_bench precedes tune_unit
- Do not skip validation step before submission
- Work units are limited (24 available), optimize tool usage
- Submission fails if any required output is missing
Current observations and environment feedback always override this skill.
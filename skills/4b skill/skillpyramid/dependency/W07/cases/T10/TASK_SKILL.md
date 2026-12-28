# Product Delivery Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assembly-driven manufacturing with core preparation and packaging to produce and deliver a qualified product.

## Possible Strategies
Follow a structured sequence of core preparation, joint shaping, assembly, calibration, and packaging to meet delivery requirements. Process the form_core, shape_joint, assemble_unit, calibrate_bench, tune_unit, and package_unit in order, ensuring all prerequisites are met before proceeding.

## Retrieved Lessons
- **assembly-driven-manufacturing**: Sequence of core preparation, joint shaping, assembly, calibration, and packaging.
- **dependency-w07-r08**: Delivery requirements include core processing, joint shaping, assembly, calibration, and packaging.
- **dependency-w07-r17**: Starting stock constraints require processing form_core even if treated_core is available.

## Execution Checklist
1. **form_core**: Run the core-forming station to produce its formed core output (requires no inputs, as it is not in starting_stock).
2. **shape_joint**: Run the joint-shaping station to produce its shaped joint output (requires formed_core from step 1).
3. **assemble_unit**: Run the assembly station to produce its assembly-station output (requires formed_core and shaped_joint from steps 1 and 2).
4. **calibrate_bench**: Run fixture calibration to produce its calibrated fixture output (requires no inputs, as it is not in starting_stock).
5. **tune_unit**: Run the tuning station to produce its tuning-station output (requires assembled_unit from step 3).
6. **package_unit**: Run the packaging station to produce its packaging-station output (requires assembled_unit and tuned_unit from steps 3 and 5).
7. **deliver**: Submit the current product for delivery acceptance and end the work order (requires packaged_unit from step 6).

## Cautions
- Ensure all prerequisite steps are completed before proceeding to the next operation.
- Monitor work units and remaining calls to avoid resource exhaustion.
- If any step fails due to missing prerequisites, re-evaluate the sequence or investigate unobserved dependencies.
- The starting_stock includes treated_core, but it is not used in this sequence as form_core is required.
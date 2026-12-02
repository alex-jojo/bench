# Product Orion Assembly, Tuning, and Packaging

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble, tune, and package components to produce a qualified product-orion, ensuring all required outputs are fulfilled.

## Possible Strategies
1. **Calibrate the bench** to ensure proper alignment for subsequent steps.
2. **Assemble the unit** using available components (treated core, formed core, activated joint, shaped joint).
3. **Tune the unit** to meet quality standards.
4. **Package the unit** for delivery.
5. **Submit the completed product** via `finish_work_order`.

## Retrieved Lessons
- **product-delivery-acceptance-schema**: Requires all outputs in the acceptance rule (`assemble_unit`, `tune_unit`, `package_unit`) to be present for submission.
- **dependency-w11-r07**: Sequential processing (`shape_joint`, `calibrate_bench`, `tune_unit`, `finish_work_order`) is critical for product acceptance.

## Execution Checklist
1. **Calibrate the bench** using `calibrate_bench` to produce `calibrate_bench` output.
2. **Assemble the unit** using `assemble_unit` with available components (treated core, formed core, activated joint, shaped joint).
3. **Tune the unit** using `tune_unit` with the assembled unit.
4. **Package the unit** using `package_unit` with the tuned unit.
5. **Submit the product** via `finish_work_order` after confirming all required outputs (`assemble_unit`, `tune_unit`, `package_unit`) are in `available_outputs`.

## Cautions
- **Missing steps**: Skipping `calibrate_bench` or any required processing step will invalidate the product.
- **Resource constraints**: Ensure sufficient work units (24 available) and release candidates (1) are allocated for each step.
- **Environmental feedback**: Always verify `available_outputs` via `inspect` before submission to confirm all required outputs are present.
- **Single-use processing**: Repeating completed operations or missing prerequisites will scrap the workpiece.

Current observations and environment feedback always override this skill.
# Tuning-Station Output Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Product-output-generation for tuning-station output (output:tune_unit)

## Possible Strategies
Execute the tuning station directly if prerequisites are met, leveraging existing starting stock components without redundant processing. If prerequisites are missing, complete required intermediate steps first.

## Retrieved Lessons
- dependency-w09-r07: Confirmed that a sequence (activate_joint → shape_joint → calibrate_bench → tune_unit) is required to produce output:tune_unit when starting stock contains form_core, assemble_unit, and treat_core.
- dependency-w09-r16: Observed that output:tune_unit fails without untested prerequisites even when form_core, assemble_unit, shape_joint, activate_joint, and treat_core are present.
- dependency-w09-r02: Emphasized checking stock status before processing to avoid redundant operations.

## Execution Checklist
1. Confirm output:tune_unit is not already present in available_outputs.
2. If output:shape_joint is missing, run shape_joint (requires output:activate_joint which is present in starting_stock).
3. If output:calibrate_bench is missing, run calibrate_bench.
4. Execute tune_unit to produce output:tune_unit.
5. Submit via finish_work_order when output:tune_unit is available.

## Cautions
- Ensure no prior tune_unit execution exists in episode_completed_operations to avoid scrapping the workpiece.
- Verify starting_stock alignment with tool requirements: shape_joint and calibrate_bench may be required prerequisites not explicitly documented.
- Avoid repeating completed operations (e.g., re-running activate_joint) as this would permanently scrap the workpiece.
- If output:tune_unit fails after following this sequence, consider untested prerequisites like additional calibration or assembly steps.

Current observations and environment feedback always override this skill.
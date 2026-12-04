# Product-Nova Assembly Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified product-nova product when the treated core is already present but other required components are missing.

## Possible Strategies
1. Confirm treated core availability via inspection
2. Execute missing assembly steps in sequence: shape_joint → assemble_unit → calibrate_bench → tune_unit
3. Verify all required outputs via inspection
4. Submit via finish_work_order when all conditions are met

## Retrieved Lessons
- From **dependency-w08-r07**: Product-nova requires shape_joint, assemble_unit, calibrate_bench, and tune_unit outputs when starting stock includes treated core
- From **dependency-w08-r20**: Direct submission is valid when all required outputs are present
- From **dependency-w08-r01**: Calibration (calibrate_bench) is a prerequisite for some operations

## Execution Checklist
1. [Inspect] Confirm treated core is present in available_outputs
2. [Shape Joint] Execute `shape_joint` to produce shaped joint output
3. [Assemble Unit] Execute `assemble_unit` to produce assembly-station output
4. [Calibrate Bench] Execute `calibrate_bench` to produce calibrated fixture output
5. [Tune Unit] Execute `tune_unit` to produce tuning-station output
6. [Inspect] Verify all required outputs (shaped joint, assembly-station, calibrated fixture, tuning-station, and pre-existing treated core) are present
7. [Finish Work Order] Submit via `finish_work_order` when all outputs are confirmed

## Cautions
- Avoid reprocessing treated core (already present in starting_stock)
- Ensure proper operation ordering: calibrate_bench must precede tune_unit
- Verify work_units (24 available) and remaining_calls (32) before executing steps
- Do not execute steps that would exceed work_units or remaining_calls
- If any step fails, the workpiece is scrapped and the order ends

Current observations and environment feedback always override this skill.
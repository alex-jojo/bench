# Plan Walls with Scheduled Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce `walls_with_openings` and obtain accepted publication. Plan backward from the work order’s acceptance artifacts, reuse confirmed outputs, and spend calls only on missing prerequisites and submission.

## Possible Strategies
Prefer a verified route whose starting inventory matches the current stock. If no complete route matches, join a verified prefix to a verified continuation only when the prefix produces the inventory required to start that continuation, or when the continuation’s prerequisites are independently established.

For stock containing `source_sheets` and `west_metric`, reuse the west calibration. The verified R19 prefix produces `east_metric` and then `assembled_plan`, reproducing the full R14 starting stock. Continue with R14’s verified wall-opening route rather than adding mosaic calibration or room and floor work.

## Retrieved Lessons
- `dependency-fp01-r19` verifies east calibration and stitching from the supplied west calibration, then wall processing through the network. The wall network is an intermediate, not an acceptance artifact for this order.
- `dependency-fp01-r14` verifies production and accepted publication of walls with openings from `source_sheets`, `east_metric`, `west_metric`, and `assembled_plan`, without mosaic calibration, room tracing, or floor slabs.
- `dependency-fp01-r05` verifies a shorter suffix when the matching geometry is already stocked. `dependency-fp01-r03` likewise verifies the wall suffix from supplied split axes and shows that a walls-only result is not a complete floor-and-wall model. Neither justifies skipping missing geometry in the current stock.
- `dependency-fp01-r08` verifies that door positions can be resolved before footprints and solids under its recorded conditions. The R14 order is a verified sequence, not a rule that extrusion must precede door resolution.
- `plan-fp01-from-acceptance` contributes the action gate: check confirmed inputs, skip existing outputs, and review each receipt before committing the next call.

## Execution Checklist
1. Confirm the acceptance artifact and submission tool. For this order, the required artifact is `walls_with_openings` and the submission tool is `publish`. Count one work unit and one call per missing processing step, and reserve one call for publication. The route below uses nine work units and ten calls from the stated stock, fitting the budget of 12 work units and 14 calls.
2. Follow the verified prefix and continuation below. Each row in the sequence names the output to confirm before advancing. Treat the accumulated inventory as the demonstrated context for the next step, not as a claim about its exact minimum inputs.
   1. `calibrate_east_sheet` → `east_metric`, from the supplied sheets and west calibration.
   2. `stitch_sheets` → `assembled_plan`, with both fragment calibrations confirmed.
   3. `extract_wall_axes` → `wall_axes`, once the full R14 starting inventory is confirmed.
   4. `split_intersections` → `split_axes`.
   5. `weld_endpoints` → `wall_network`.
   6. `build_wall_footprints` → `wall_footprints`.
   7. `extrude_walls` → `wall_solids`.
   8. `resolve_door_positions` → `door_positions`.
   9. `cut_openings` → `walls_with_openings`, with both `wall_solids` and `door_positions` confirmed.
3. Before each call, verify that the order is open, the planned output is absent, the demonstrated input context is confirmed, and the remaining budget covers the missing work and submission. Issue one action at a time. If a receipt contains `available_outputs`, replace the inventory with that list rather than merging it with earlier state. Use `inspect` only if needed to recover missing state; it costs a call even though it consumes no work units.
4. Use `publish` only after `walls_with_openings` is confirmed and any other explicitly stated acceptance requirements are met. Verify that publication was accepted.

## Cautions
Never rerun a producer for a stocked or completed output. Repeating processing or attempting it with a missing input voids the only candidate. At zero work units, processing has no effect. An `invalid_action_format` receipt spends a call but executes no action; if the order remains open, recheck the budget and choose the next single action from the last confirmed inventory. Do not probe readiness by publishing: submission ends the order even if rejected.

Current observations and environment feedback always override this skill.
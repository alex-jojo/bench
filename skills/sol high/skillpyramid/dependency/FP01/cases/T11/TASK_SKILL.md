# Plan Floor Slabs from Confirmed Stock

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce `floor_slabs` for every enclosed room and obtain an accepted publication. For a floor-only order, `floor_slabs` is the required acceptance artifact; finished walls and scheduled openings are not part of the deliverable.

## Possible Strategies
Plan backward from `floor_slabs` through room boundaries and wall topology. Match the confirmed stock to a verified point in the floor route, then perform only the missing processing. If the acceptance artifact is already confirmed, go directly to publication. Reserve one call for publication and avoid inspection when the confirmed inventory and resources already establish the next action.

## Retrieved Lessons
- `plan-fp01-from-acceptance`: Start with the acceptance artifacts. Match the full inventory needed for a verified route segment rather than relying on one shared artifact or on tool descriptions.
- `dependency-fp01-r12`: The accepted floor route stitched two calibrated fragments, then extracted axes, split intersections, welded endpoints, traced rooms, and built slabs. The current stock matches the inventory immediately after stitching: `source_sheets`, `assembled_plan`, `east_metric`, and `west_metric`. Resume at axis extraction. This route did not need `metric_mosaic`.
- `dependency-fp01-r20`: With that drawing stock plus `wall_axes` and `split_axes`, the accepted floor route resumed at endpoint welding, then traced rooms and built slabs. This verifies the later route segment without requiring a wall-solids or openings branch.
- The R03, R09, and R05 routes distinguish floor work from finished-wall work. Do not copy wall footprint, extrusion, door positioning, or opening-cutting steps into this floor-only route.

## Execution Checklist
1. Confirm the required output and seed the inventory from `starting_stock`. The supplied `assembled_plan`, `east_metric`, and `west_metric` already account for stitching and both sheet calibrations; do not rerun their producers.
2. From the matched drawing stock, budget **five work units and six calls**, including publication. The observed 12 work units and 14 calls are sufficient. Use the following sequence as a cumulative inventory check, not as proof that each listed artifact is the only input:
   - With `source_sheets`, `assembled_plan`, `east_metric`, and `west_metric` confirmed, use `extract_wall_axes` to produce `wall_axes`.
   - With that stock and `wall_axes` confirmed, use `split_intersections` to produce `split_axes`.
   - With the preceding inventory and `split_axes` confirmed, use `weld_endpoints` to produce `wall_network`.
   - With the preceding inventory and `wall_network` confirmed, use `trace_rooms` to produce `room_boundaries`.
   - With the preceding inventory and `room_boundaries` confirmed, use `build_floor_slabs` to produce `floor_slabs`.
3. Issue one action at a time. Before processing, verify that the order is open, the output is absent, the verified input context is present, and there is enough budget for the remaining route. Check each receipt for the expected output. If it includes `available_outputs`, replace the confirmed inventory with that list; do not merge it with older stock. If the expected output is not confirmed, reassess before advancing. Use `inspect` only if uncertainty about inventory or resources affects the next decision.
4. Use `publish` only after `floor_slabs` and any other explicitly required acceptance artifacts are confirmed. Publication ends the order; verify acceptance from its receipt.

## Cautions
A repeated processing operation or one attempted with a missing input voids the only candidate. Do not probe dependencies with processing. The verified route shows that the recorded inventory was sufficient; it does not establish the minimum inputs for each tool or whether alternate calibration routes work. Inspection can confirm stock and resources, not undocumented dependencies.

With zero work units, processing has no effect. An `invalid_action_format` receipt spends one call and executes nothing. If the order remains open, update the call budget and choose the next single action from the last confirmed inventory.

Current observations and environment feedback always override this skill.
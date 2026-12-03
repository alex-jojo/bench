# Plan Door Positions from Confirmed Stock

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and publish `door_positions` for an order requesting scheduled door locations in model coordinates. The acceptance artifact for this order is `door_positions`, not a complete building model or walls with openings.

## Possible Strategies
Plan backward from acceptance. If `door_positions` is already confirmed, publish directly. Otherwise, select the shortest verified route that fits the confirmed inventory. Reuse supplied and completed outputs; continue from an intermediate only when the current inventory matches the demonstrated context for the next action or its prerequisites are independently established.

With `source_sheets`, `east_metric`, and `west_metric` supplied and no later outputs confirmed, the supported route takes five processing calls and one publication call, using five work units. It fits the stated budget of 14 calls and 12 work units without an initial inspection.

## Retrieved Lessons
- `dependency-fp01-r08` verified the route from the same supplied stock through `door_positions`, without mosaic calibration, wall footprints, wall solids, or floor slabs. Use that prefix, not the later complete-model work.
- `dependency-fp01-r01` verified acceptance for a door-position order after the same downstream sequence, with west calibration performed first because it was missing there. `dependency-fp01-r19` likewise shows how to reuse a supplied calibration and distinguishes `wall_network` from a finished deliverable.
- `dependency-fp01-r03` and `dependency-fp01-r05` show that resolving positions after extrusion can work, not that extrusion is required. The matching R08 route resolved positions before any extrusion.
- `plan-fp01-from-acceptance` supports choosing a route by acceptance requirements and confirmed stock, then checking each action separately.

## Execution Checklist
1. Confirm that the order requires `door_positions` and specifies `publish`. Initialize confirmed inventory from `starting_stock`. Both fragment calibrations are already complete; do not repeat them.
2. For the matching stock, use the following sequence. Each step assumes the supplied artifacts and preceding outputs remain confirmed. These are demonstrated input contexts, not claims about exact prerequisite sets.
   1. `stitch_sheets` → confirm `assembled_plan`.
   2. `extract_wall_axes` → confirm `wall_axes`.
   3. `split_intersections` → confirm `split_axes`.
   4. `weld_endpoints` → confirm `wall_network`.
   5. `resolve_door_positions` → confirm `door_positions`.
3. Before each processing call, verify that the order is open, the required inputs are confirmed, the action has not already run, and a work unit and enough calls remain to finish. Send one action and review its receipt before proceeding. If the receipt includes `available_outputs`, replace the confirmed inventory with that list; do not merge it with older stock. If the expected output is not confirmed, reassess rather than advancing or retrying blindly.
4. Once `door_positions` is confirmed, use `publish` and check that publication was accepted. Do not add geometry, room, or floor work before submitting.

## Cautions
Duplicate or missing-input processing can void the only candidate. The verified sequence is sufficient for the matching stock; it does not prove that every intermediate is strictly required. Do not test shortcuts based on tool descriptions alone.

Use `inspect` only when it can resolve material uncertainty about inventory, successful episode operations, or resources. It costs a call even though it uses no work unit. An `invalid_action_format` receipt consumes a call but executes no action; if the order is still open, choose the next single action from the last confirmed inventory. Never use publication to probe readiness: it ends the order.

Current observations and environment feedback always override this skill.
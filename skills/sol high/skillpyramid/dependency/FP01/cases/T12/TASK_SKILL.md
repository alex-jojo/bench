# Complete a Floor-Plan Model from Confirmed Stock

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver room floors and walls with all scheduled door openings without repeating single-use processing. For this FP01 `complete_model` order, publication requires confirmed `floor_slabs` and `walls_with_openings`, not a literal `complete_model` artifact in inventory.

## Possible Strategies
Work backward from the two acceptance artifacts. For each missing artifact, identify its producer and the confirmed inputs or demonstrated inventory context that make the action legal. Stop tracing a branch as soon as its required artifact is already available.

For the supplied stock, `room_boundaries`, `wall_footprints`, and `door_positions` are already confirmed, along with the earlier drawing and wall-network artifacts. Keep the remaining steps in the order demonstrated by the successful complete-model route: extrude the walls, cut the openings, build the floor slabs, then publish. This requires three work units and four calls, including publication. Each of the three missing processing outputs has its own producer, so no shorter route is supported for this stock.

## Retrieved Lessons
- `plan-fp01-from-acceptance` and `dependency-fp01-r09` establish the two-artifact publication gate. R09 also supplies the successful processing order; omit steps whose outputs are already confirmed rather than replaying the full route.
- `dependency-fp01-r05` corroborates extrusion from the prepared footprint context and cutting after solids and door positions are available. It does not establish an exhaustive prerequisite list.
- `dependency-fp01-r03`, `dependency-fp01-r08`, and `dependency-fp01-r19` show why partial results are not enough: finished walls alone, slabs with door positions but no finished walls, and a wall network alone all failed publication.

## Execution Checklist
1. Initialize confirmed inventory from `starting_stock`. Before each action, check that the order is open and a call remains. For processing, also check that a work unit remains, the producer has not already run, and its required inputs or demonstrated inventory context are confirmed. Skip a producer if its output is already confirmed.
2. With `wall_footprints` and the supplied upstream drawing context confirmed, call `extrude_walls` if `wall_solids` is missing. Confirm `wall_solids` before proceeding.
3. With `wall_solids` and the supplied `door_positions` confirmed, call `cut_openings` if `walls_with_openings` is missing. Confirm `walls_with_openings`.
4. With `room_boundaries` and the preceding route outputs confirmed, call `build_floor_slabs` if `floor_slabs` is missing. Confirm `floor_slabs`. Keeping this step after opening cuts reproduces the demonstrated slab-building context without assuming that room boundaries are its only prerequisite.
5. After every call, use any `available_outputs` list as the complete current inventory; do not merge it with older state. If no list is returned, credit an output only when the receipt explicitly confirms it. Use `inspect` only if unresolved inventory or resource information is needed for the next decision.
6. Call `publish` only when both `floor_slabs` and `walls_with_openings` are confirmed. The publication receipt determines whether the order was accepted.

## Cautions
Do not repeat room tracing, footprint construction, door resolution, or earlier drawing preparation for the supplied stock. Do not add mosaic calibration merely because `metric_mosaic` is absent; the successful complete-model route did not need it. If stock differs, establish the next action's prerequisites rather than guessing from its name.

Send one action per call. Repeated processing or processing with a missing input voids the candidate. Processing with zero work units has no effect. An `invalid_action_format` receipt costs a call but executes nothing; if the order remains open, choose the next single action from the last confirmed inventory. Publication ends the order, so never use it to test readiness.

Current observations and environment feedback always override this skill.
# Complete FP01 Walls With Scheduled Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce `walls_with_openings` and obtain an accepted publication for a walls-only FP01 work order. Minimize calls, including submission, while protecting the single release candidate.

## Possible Strategies
Plan backward from the complete acceptance requirement. Cutting the openings brings together the full-height wall solids and the scheduled door positions. Reuse any confirmed artifacts that already satisfy those needs. For missing artifacts, prefer a demonstrated route whose starting stock matches the current inventory, or resume a demonstrated route from a confirmed intermediate state. Do not replay completed processing merely to reproduce a recorded sequence.

## Retrieved Lessons
- `dependency-fp01-r03` demonstrates the wall-processing sequence from the exact stock in this order. It produced `walls_with_openings`; its publication was rejected because that order also required floors.
- `dependency-fp01-r18` and `dependency-fp01-r14` demonstrate accepted walls-only publications after the same downstream wall sequence. Both reached the current starting state through earlier processing, which need not be repeated here.
- `dependency-fp01-r05` supports the sequence from wall footprints through publication, but its starting stock already contained a wall network and room boundaries. It is not a direct stock match. The R03, R18, and R14 routes show that tracing rooms is not needed for this wall route.
- `plan-fp01-from-acceptance` contributes the inventory gate: check acceptance first, issue one eligible action, and reassess from its receipt. `dependency-fp01-r08` shows that door resolution can precede extrusion in a demonstrated inventory context. Keeping the verified order here avoids an unsupported shortcut and costs no extra calls.

## Execution Checklist
1. Read the required artifacts, submission tool, stock, and remaining budgets. This order requires `walls_with_openings` and specifies `publish`. Its starting stock is `assembled_plan`, `east_metric`, `source_sheets`, `split_axes`, `wall_axes`, and `west_metric`. Those artifacts are already available: do not recalibrate the fragments, stitch the sheets, extract the axes, or split them again.
2. With that stock confirmed, use the demonstrated continuation below. The artifact checks are checkpoints within the verified stock context, not exhaustive input specifications.

   - `weld_endpoints` from the supplied `split_axes`; confirm `wall_network`.
   - `build_wall_footprints` after confirming `wall_network`; confirm `wall_footprints`.
   - `extrude_walls` after confirming `wall_footprints`; confirm `wall_solids`.
   - `resolve_door_positions` in the confirmed route state after extrusion; confirm `door_positions`. Do not infer that extrusion is itself a prerequisite.
   - `cut_openings` once `wall_solids` and `door_positions` are confirmed in the route state; confirm `walls_with_openings`.

3. Before each processing call, check that the order is open, the named output is missing, the prerequisite state is supported by the confirmed inventory, and a work unit remains. Keep enough calls for the outstanding processing and submission. This continuation needs five processing calls and five work units, plus one call to publish. The initial 14 calls and 12 work units cover it without an inspection.
4. After each call, replace the tracked inventory with the receipt’s `available_outputs` whenever present; do not merge it with stale stock. Confirm the expected output before proceeding. Use `inspect` only if the confirmed inventory or resources are too uncertain to choose a safe next action. An `invalid_action_format` receipt consumes one call and executes nothing; if the order remains open, choose the next single action from the last confirmed inventory.
5. Once every acceptance artifact is confirmed—`walls_with_openings` for this order—use `publish` and check for acceptance. Publication ends the order; do not use it as a readiness probe.

## Cautions
A repeat or a processing call with a missing input voids the only candidate. Never probe prerequisites with a processing call, and do not process with zero work units. Tool descriptions and successful sequences do not prove exact minimal input sets. The demonstrated continuation needs no `metric_mosaic`, `room_boundaries`, or `floor_slabs`; do not generalize that to other stock or deliverables. Six calls is the supported route length for this stock, not a universal minimum.

Current observations and environment feedback always override this skill.
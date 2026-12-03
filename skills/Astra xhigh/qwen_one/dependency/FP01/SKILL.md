# Publish a floor-plan deliverable

Read the requested deliverable and the complete `starting_stock`. Each listed output means its producing operation has already run. Use the route below only as far as the requested artifacts require, skipping every supplied or newly completed output.

**Prepare the wall network.** From `source_sheets`, use `calibrate_east_sheet` for `east_metric` and `calibrate_west_sheet` for `west_metric`. R11 steps 1–3 calibrate both fragments and then stitch. R01 and R02 each start with a different calibrated fragment and run only the other calibration. Once both are ready, build the network in four steps.

1. `stitch_sheets` adds `assembled_plan`.
2. `extract_wall_axes` adds `wall_axes`.
3. `split_intersections` adds `split_axes`.
4. `weld_endpoints` adds `wall_network`.

R12 steps 1–4 complete this sequence. No accepted order uses `calibrate_mosaic` or contains its `metric_mosaic` output. The supplied records establish a working fragment-calibration route and leave the legality of an alternative mosaic-calibration route unresolved.

| Requested deliverable | Missing work after the network is available | Acceptance evidence |
|---|---|---|
| Door-position table | `resolve_door_positions` adds `door_positions`. Publish there. | R16 steps 3–4 accept without footprints or solids. R13 steps 4–5 reject a footprint-only substitute. |
| Room floors | `trace_rooms` adds `room_boundaries`, then `build_floor_slabs` adds `floor_slabs`. | R20 steps 2–4 accept with no wall solids or doors. R15 step 6 rejects walls and door positions without floors. |
| Wall model | `build_wall_footprints` adds `wall_footprints`, then `extrude_walls` adds `wall_solids`. Obtain `door_positions` from the network. With both solids and positions ready, `cut_openings` adds `walls_with_openings`. | R14 steps 4–8 accept without room tracing or floors. R04 step 4 rejects with positions, footprints and floors but no walls with openings. |
| Complete model | Produce both `floor_slabs` and `walls_with_openings` on the shared network, then `publish`. There is no separate complete-model processing tool. | R09 steps 4–7 and R10 steps 3–6 accept both outputs. R03 step 6 rejects cut walls alone. R08 step 8 rejects floors plus door positions without cut walls. |

Treat these sequences as sufficient. The failures shown are premature publications, so they do not isolate every immediate prerequisite by an attempted out-of-order operation. Floor work and wall work can be planned separately. Door positions can be resolved before building solids (R01) or afterwards (R14).

After each action, replace your inventory with the receipt's `available_outputs` whenever present. Every attempt costs a call, and each applied operation costs one work unit. Missing inputs or duplicate processing void the drawing. Processing at zero units makes no progress. `inspect` costs a call and reports only this order's completed operations alongside full stock. An `invalid_action_format` receipt executes nothing and costs a call. Resume with one action from the last confirmed inventory. Reserve one call for `publish`, which ends the order on acceptance or rejection.

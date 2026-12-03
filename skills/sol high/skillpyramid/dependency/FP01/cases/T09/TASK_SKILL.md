# Plan a Complete Floor Model from Confirmed Stock

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver `complete_model` for a single-use floor-plan work order. The verified publication gate is confirmed `floor_slabs` and `walls_with_openings`; no literal `complete_model` artifact is needed in inventory before publication.

## Possible Strategies
Plan backward from both acceptance artifacts. Stop expanding a dependency when its output is confirmed, and count shared processing only once. Prefer a verified route that matches the confirmed stock. If none matches end to end, join demonstrated segments only where the next segment's inventory conditions are reproduced or its inputs are otherwise established. Reserve one call for publication.

## Retrieved Lessons
- `dependency-fp01-r19` demonstrates the preparation route from the opposite partial calibration: calibrate the missing fragment, assemble the sheets, and reach `wall_network` without `metric_mosaic`. `dependency-fp01-r08` independently confirms the assembly-to-network segment with both fragment calibrations and the source sheets in stock. The missing west calibration from east-only stock is the corresponding preparation step, not an exact replay of R19.
- `dependency-fp01-r09` verifies the six processing actions and accepted publication from stock containing `source_sheets`, `east_metric`, `west_metric`, `assembled_plan`, `wall_axes`, `split_axes`, and `wall_network`. Match those artifacts, not the work-order identifier.
- `dependency-fp01-r03` and `dependency-fp01-r05` support the wall-opening sequence, not publication of a complete model from finished walls alone. R08 confirms that slabs and resolved door positions do not substitute for cut walls. R08 also shows that door positions and slabs can be produced before wall extrusion on its demonstrated route; R09's order is a verified sequence, not a universal dependency graph.

## Execution Checklist
1. **Initialize the inventory and budget.** For the supplied `source_sheets` and `east_metric`, treat east calibration as already complete. The route below uses five preparation calls and six finishing calls, plus `publish`: 11 work units and 12 calls out of the supplied 12 work units and 14 calls.
2. **Reach the verified wall-network stock.** Starting from the confirmed source sheets and east calibration, use `calibrate_west_sheet` to obtain the missing `west_metric`. Once the source sheets and both fragment calibrations are confirmed, use `stitch_sheets` → `assembled_plan`. With that preparation stock retained, use `extract_wall_axes` → `wall_axes`, `split_intersections` → `split_axes`, and `weld_endpoints` → `wall_network`. Each step uses the confirmed output of the preceding step in this route.
3. **Finish both branches from the matched network stock.** Use the verified R09 order for missing outputs:
   - `build_wall_footprints` from the prepared wall-network stock → `wall_footprints`.
   - `extrude_walls` with the footprints confirmed → `wall_solids`.
   - `resolve_door_positions` with the verified preparation and wall geometry in inventory → `door_positions`. This stock is sufficient in the recorded sequence; it is not a claim about the resolver's minimum inputs.
   - `cut_openings` with `wall_solids` and `door_positions` confirmed → `walls_with_openings`.
   - `trace_rooms` in the resulting verified inventory → `room_boundaries`.
   - `build_floor_slabs` with the room boundaries confirmed → `floor_slabs`.
4. **Gate every call.** Choose one required action at a time. Before processing, confirm that the order is open, the output is absent, the required inputs or demonstrated route context are present, and enough work units and calls remain for the missing work and publication. After each receipt, replace the inventory with `available_outputs` when provided and verify the expected output before advancing. Use `inspect` only if it can resolve a material inventory or resource uncertainty; it costs a call even though it uses no work units.
5. **Publish once ready.** When both `floor_slabs` and `walls_with_openings` are in the confirmed inventory, use `publish` and check the receipt for acceptance of `complete_model`. Publication ends the order.

## Cautions
- Do not run `calibrate_east_sheet` for the supplied east calibration or repeat any processing whose output is already stocked or confirmed. Do not add `calibrate_mosaic` to this route: the demonstrated preparation and the accepted finishing segment did not need `metric_mosaic`.
- Tool descriptions and successful ordering do not establish every minimum input. If the inventory no longer matches a demonstrated route and a prerequisite cannot be established, do not probe with processing. A repeated operation or missing input voids the only candidate. Processing with zero work units has no effect.
- An `invalid_action_format` receipt costs one call and executes nothing. If the order is still open, reassess the budget and choose the next single action from the last confirmed inventory. Never use publication to test readiness.

Current observations and environment feedback always override this skill.
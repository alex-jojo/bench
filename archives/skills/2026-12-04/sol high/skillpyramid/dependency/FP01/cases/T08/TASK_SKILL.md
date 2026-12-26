# Plan Room Floor Slabs from Confirmed Stock

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and publish `floor_slabs` for every enclosed room. Work backward from the required artifact, reuse supplied intermediates, and reserve one call for terminal publication.

## Possible Strategies
- **Reuse a verified floor route.** From `source_sheets`, `east_metric`, and `west_metric`, R12 verified `stitch_sheets` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs` → `publish`. This used seven calls and six work units. With those three starting artifacts plus `assembled_plan`, `wall_axes`, and `split_axes`, R20 verified the suffix beginning at `weld_endpoints`: four calls and three work units, including publication.
- **Establish drawing preparation separately for raw stock.** The current order lists only `source_sheets`, with 12 work units and 14 calls. Neither verified floor route starts there. If applicable rules establish that `calibrate_east_sheet` and `calibrate_west_sheet` each accept the supplied stock, produce the two missing fragment metrics and join the R12 route once its starting inventory is confirmed. That plan takes nine calls and eight work units from raw stock. Consider a mosaic route only if its preparation steps and its compatibility with wall-axis extraction are independently established; prefer it only if it saves calls.
- **Start at publication if the work is already done.** If the confirmed inventory already contains `floor_slabs` and any other artifacts explicitly required by the current order, no processing is needed.

## Retrieved Lessons
R12 and R20 demonstrate accepted floor publications without `metric_mosaic`, wall footprints, wall solids, door positions, or opening cuts. They verify successful inventory contexts, not the exact minimum input set for each operation or the legality of stitching raw sheets. The acceptance-first planning skill recommends joining a demonstrated route only when its inventory context is reproduced or its prerequisites are independently established. R03, R15, and R05 show why successful wall work is not evidence of floor readiness: wall artifacts do not substitute for `floor_slabs`.

## Execution Checklist
1. Read the requested acceptance artifacts, starting inventory, and budgets. Use `starting_stock` as the initial confirmed inventory; do not spend a call on `inspect` when the state needed for the decision is already known. Inspection can clarify inventory or resources, not undocumented prerequisites.
2. Work backward from `floor_slabs`. In the verified floor sequence, `stitch_sheets` produces `assembled_plan`; `extract_wall_axes` produces `wall_axes`; `split_intersections` produces `split_axes`; `weld_endpoints` produces `wall_network`; `trace_rooms` produces `room_boundaries`; and `build_floor_slabs` produces `floor_slabs`. Use the full demonstrated stock and preceding outputs as evidence for each step, rather than treating the preceding output as its sole input.
3. Before each processing call, confirm that the output is absent, the operation has not already completed, the required inputs are present, and at least one work unit remains. Check that the remaining plan fits the call budget with publication included. Execute only the next single supported action. If preparation prerequisites are not established, do not probe with processing.
4. After each receipt, replace the inventory with `available_outputs` whenever supplied; do not merge the list with older state. Confirm the expected output before advancing. An `invalid_action_format` receipt spends one call and executes no action. If the order remains open, reassess the next single action from the last confirmed inventory and updated budget.
5. Call `publish` only after `floor_slabs` and every other required acceptance artifact are confirmed. Completion means the publication receipt confirms acceptance, not merely that slab processing succeeded.

## Cautions
Repeating completed processing or calling it with a missing input permanently voids the only candidate. Processing at zero work units has no effect. Every attempted action costs one call, even though inspection and publication cost no work units. Do not infer calibration order or prerequisites from tool names, add wall or opening work to a floor-only route, or use terminal publication to test readiness.

Current observations and environment feedback always override this skill.
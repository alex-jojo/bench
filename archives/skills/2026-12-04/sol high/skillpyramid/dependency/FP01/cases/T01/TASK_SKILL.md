# Plan an FP01 Complete Model from Confirmed Inventory

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose

Deliver room floor slabs and walls with all scheduled door openings in a single-use FP01 work order. For `complete_model`, verify `floor_slabs` and `walls_with_openings` before publication, along with any additional artifacts explicitly required by the current order. `complete_model` is the deliverable label, not a separate processing output.

## Possible Strategies

Work backward from acceptance. Reuse stocked artifacts, count shared drawing and wall-network processing once, and reserve one call for publication. When no single verified run starts from the current stock, combine route segments only if the confirmed inventory reproduces the next segment’s demonstrated input context or its prerequisites are otherwise established. A successful sequence shows that its inventory was sufficient; it does not prove that every item or ordering was necessary.

## Retrieved Lessons

- `dependency-fp01-r19` verified the route from `source_sheets` and `west_metric` to `wall_network` without `metric_mosaic`. The network was not enough to publish a complete model.
- `dependency-fp01-r09` verified the continuation from that network inventory through both finished branches and accepted publication. Its seven-call count starts at the network, not at the source sheets.
- `dependency-fp01-r03` confirmed that finished walls without floor slabs were insufficient. `dependency-fp01-r08` confirmed that floor slabs and resolved doors without cut walls were also insufficient. `dependency-fp01-r05` verified a wall-only route, not acceptance of the complete model.
- `plan-fp01-from-acceptance` supports choosing routes by matching the full inventory context, then checking each action against the latest confirmed state.

## Execution Checklist

1. **Read the target, stock, and budget.** Treat `starting_stock` as confirmed inventory before the first call. Each stocked processing output represents a producer that already ran. If all acceptance artifacts are already present, proceed directly to the submission check.

2. **For source-only FP01 stock, bridge to the verified R19 prefix.** R19 supplied exactly `source_sheets` and `west_metric`. Under the FP01 rule that prepared stock lists every intermediate used, this supports `calibrate_west_sheet` from `source_sheets`: no other named processing output was used to prepare that stock. This first step is inferred from complete stock, not independently receipt-tested by the supplied runs. It does not establish that west-first is mandatory or that every calibration route is equivalent.

3. **From confirmed `source_sheets` and `west_metric`, follow the R19 prefix.** Each pair below gives the action and its expected output. Confirm each output before considering the next action:
   - `calibrate_east_sheet` → `east_metric`
   - `stitch_sheets` → `assembled_plan`
   - `extract_wall_axes` → `wall_axes`
   - `split_intersections` → `split_axes`
   - `weld_endpoints` → `wall_network`

4. **Match the R09 continuation.** The demonstrated entry inventory is `source_sheets`, `west_metric`, `east_metric`, `assembled_plan`, `wall_axes`, `split_axes`, and `wall_network`. From that inventory, the verified order is:
   - `build_wall_footprints` → `wall_footprints`
   - `extrude_walls` → `wall_solids`
   - `resolve_door_positions` → `door_positions`
   - `cut_openings` → `walls_with_openings`
   - `trace_rooms` → `room_boundaries`
   - `build_floor_slabs` → `floor_slabs`

   This sequence avoids guessing at the exact resolver or room-tracing inputs. If starting farther along, skip stocked outputs and verify that the remaining steps still have their demonstrated input context. The composed source-only route uses 12 work units and 13 calls including `publish`, leaving one call and no spare work units under the stated 14-call, 12-unit budget.

5. **Check eligibility before every call.** Propose one action only. For processing, confirm that its output is needed and absent, its producer has not already run, its inputs are supported by the confirmed inventory, and at least one work unit remains. Count the planned remaining processing calls plus publication against the remaining call budget. After each receipt, replace the inventory with `available_outputs` if supplied; never treat that list as a delta. If a receipt does not confirm the expected result, reassess rather than advancing or retrying blindly. Use `inspect` only if it can resolve an inventory or resource uncertainty that changes the next decision.

6. **Publish only the complete candidate.** Confirm `floor_slabs`, `walls_with_openings`, and any additional explicit acceptance artifacts in the latest inventory. Then use `publish` and check the terminal receipt for acceptance.

## Cautions

- Repeating completed processing or attempting it with missing inputs voids the only candidate. At zero work units, processing cannot help.
- Do not add `calibrate_mosaic` to the demonstrated route: neither the R19 prefix nor the accepted R09 continuation used `metric_mosaic`. This does not establish that every FP01 route can omit it.
- An `invalid_action_format` receipt spends one call and executes nothing. If the order remains open, choose the next single action from the last confirmed inventory.
- Publication is terminal even on rejection. Never use it to probe readiness. The composed route is supported by matching inventories, not a proof that no shorter legal route exists.

Current observations and environment feedback always override this skill.
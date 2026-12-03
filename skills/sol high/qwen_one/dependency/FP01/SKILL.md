# FP01 skill: Complete a floor-plan work order

Start from `starting_stock`. Work backward from the requested deliverable, reuse every supplied artifact, and run only its missing producers. Submit with `publish` once the required artifacts are confirmed. Budget one call and one work unit per missing processing step, plus one call and no work units for publication.

## Supported processing routes

- **Shared preparation:** From `source_sheets`, use `calibrate_east_sheet` → `east_metric` and `calibrate_west_sheet` → `west_metric`. Reuse either metric if supplied; if both are missing, use the observed east-then-west order. With both metrics, run `stitch_sheets` → `assembled_plan`, `extract_wall_axes` → `wall_axes`, `split_intersections` → `split_axes`, then `weld_endpoints` → `wall_network`. R01/R02 fill opposite missing metrics; R11 completes both from raw sheets; R16 and R20 resume from supplied axes and split axes, respectively.
- **Doors:** From the shared wall network, use `resolve_door_positions` → `door_positions`. R01/R16 publish successfully without footprints, solids, or room artifacts. R13 has footprints but no door positions and is rejected.
- **Floors:** From the wall network, use `trace_rooms` → `room_boundaries`, then `build_floor_slabs` → `floor_slabs`. R02/R12/R20 publish successfully without door or wall-solid processing.
- **Walls with openings:** From the wall network, use `build_wall_footprints` → `wall_footprints`, then `extrude_walls` → `wall_solids`. Once `wall_solids` and `door_positions` are present, use `cut_openings` → `walls_with_openings`. Door positions can be resolved before extrusion (R04). R14/R18 publish the cut walls without room artifacts; R04’s floors and door positions do not substitute for cut walls.

## Publication gates

For a door table, room floors, or a wall model, confirm `door_positions`, `floor_slabs`, or `walls_with_openings`, respectively. For `complete_model`, confirm **both `floor_slabs` and `walls_with_openings`**; no separate model-building call is observed. R09/R10 are accepted with both. R03 is rejected with cut walls but no floors; R08 is rejected with floors and door positions but no cut walls. These rejections do not invalidate the successful processing steps that preceded them.

## Execution and limits of the evidence

Send one named action with the current `work_order_id`. Treat each receipt’s `available_outputs` as the complete inventory, not a delta. Skip `inspect` when stock and receipts already confirm the state; it costs a call, even though it costs no work units. An `invalid_action_format` receipt spends a call but executes nothing: if still open, retry with one valid action chosen from the last confirmed inventory. Never repeat completed processing or risk processing with a missing input: either voids the candidate. Processing at zero work units has no effect. Publication ends the order even if rejected.

The routes above are observed safe routes, not proofs of exact direct dependencies. In particular, west calibration without east and stitching with only one metric were not tested. `calibrate_mosaic` was never used and `metric_mosaic` was absent from accepted inventories, so omit it on these routes; its legality or use as an alternative is unresolved. Accepted inventories also retain upstream artifacts, so the records do not isolate whether publication checks any of those independently.
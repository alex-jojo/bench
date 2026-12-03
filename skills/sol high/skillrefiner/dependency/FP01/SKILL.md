---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Choose the next action
1. Derive the full acceptance checklist from the current work order. Work backward from each missing required artifact: reuse confirmed outputs and run only missing producers and their supported prerequisites. If an output is already confirmed, skip its producer and any upstream work needed only to produce it.
2. Use `starting_stock` as the initial confirmed inventory. When a receipt includes `available_outputs`, replace the inventory with that complete list. An `invalid_action_format` receipt executes nothing; if the order remains open, choose the next single action from the last confirmed inventory.
3. Before a processing call, verify that the operation has not already run, its inputs are confirmed, and a work unit is available. Repeating processing or calling it with a missing input voids the candidate. The FP01 sequences below are verified execution orders for the stated cases, not proof that every adjacent step is a mandatory dependency.
4. Use `publish` as soon as the latest confirmed inventory contains **every** artifact on the current order's acceptance checklist. A successful intermediate step or one finished branch is not enough. Never use `publish` to test readiness: it ends the order. Do not spend a call on `inspect` when starting stock or a receipt already confirms the inventory you need.

## Verified FP01 routes

- **Door-position table only — require `door_positions`.** When starting from `wall_axes`, the verified downstream route is `split_intersections` → `weld_endpoints` → `resolve_door_positions`. If axes must be extracted, use `extract_wall_axes` on the assembled plan. If the plan is missing and the east fragment is already calibrated, the verified lead-in is `calibrate_west_sheet` → `stitch_sheets`, reusing any confirmed output. Publish on `door_positions` only if the order requires no other artifact. This route did not need `metric_mosaic`.
- **Room floors only — require `floor_slabs`.** For the demonstrated stocks, if the assembled plan is needed and absent, reuse confirmed fragment calibrations, calibrate any missing fragment, and stitch. Then use only the needed steps from `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs`. Publish on `floor_slabs` only if the order requires no other artifact. This route did not need mosaic calibration, wall solids, or opening cuts.
- **Wall model with scheduled openings — require `walls_with_openings`.** With `assembled_plan`, `east_metric`, `west_metric`, and `wall_axes` confirmed, use only the needed steps from `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`. Neither `wall_solids` nor `door_positions` satisfies the wall-model requirement. Publish only when `walls_with_openings` and any other required artifacts are confirmed.
- **Room floors plus walls with scheduled openings — require both `floor_slabs` and `walls_with_openings`.** With `source_sheets`, `assembled_plan`, `east_metric`, `west_metric`, `wall_axes`, `split_axes`, and `wall_network` confirmed, one verified order is `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `trace_rooms` → `build_floor_slabs`. Skip confirmed outputs and work needed only for a branch that is already complete. The wall-first order does not make the wall branch a prerequisite for floors. Publish directly from the confirmed inventory once both artifacts are present; the demonstrated route needed neither inspection nor mosaic calibration.

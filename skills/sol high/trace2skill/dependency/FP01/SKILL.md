---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


- **Identify every acceptance artifact by exact name.** A delivery of room floors and walls with scheduled openings requires both `floor_slabs` and `walls_with_openings`. Earlier plan or wall outputs do not substitute for either. A door-position table requires `door_positions` from `resolve_door_positions`; neither `split_axes` nor `wall_footprints` satisfies that requirement or proves the resolver is ready.
- **Plan backward from missing artifacts.** Use `starting_stock` as the initial confirmed inventory and treat each stocked output's producer as completed. Use the tool interface and recorded histories to trace prerequisites, stopping each branch at a confirmed output. Run only needed, not-yet-completed operations, one at a time, with every input confirmed. If a needed `assembled_plan` is missing, reuse stocked calibrated fragments: calibrate only a missing fragment, then stitch once both are confirmed. Reuse `wall_axes` for `split_intersections` and `wall_network` for `build_wall_footprints` when those outputs are needed; do not rebuild their inputs.
- **Keep processing scoped to the delivery.** The recorded door-position route used `wall_network` without mosaic calibration, room tracing, wall extrusion, or opening cuts. The recorded slab route used `weld_endpoints` to produce `wall_network` from `split_axes`, then `trace_rooms` for `room_boundaries` and `build_floor_slabs` for `floor_slabs`. Resume from the furthest confirmed output on that route; the recorded route needed neither mosaic calibration nor wall-solid or opening work. If `walls_with_openings` is missing, use `extrude_walls` only if `wall_solids` is missing, and confirm both `wall_solids` and `door_positions` before `cut_openings`. Skip room tracing and slab construction for a wall-only delivery.
- **Use the latest inventory to decide when to publish.** Replace the confirmed inventory with each receipt's `available_outputs` list when present. Skip `inspect` if the confirmed inventory already determines the next action. Call `publish` as soon as every acceptance artifact is confirmed, including when all are in `starting_stock`. If anything is missing, continue only with needed processing whose inputs are confirmed. Never use `publish` to test readiness: it ends the order even if rejected.

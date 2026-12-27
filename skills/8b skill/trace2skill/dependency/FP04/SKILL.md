---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


### Critical Workflow Requirements
- **Initial Inventory Check**: Confirm inventory contains `assembled_plan`, `metric_mosaic`, `wall_network`, `source_sheets`, `split_axes`, and `wall_axes`
- **Mandatory Processing Sequence**: Execute in this order: `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `split_intersections` → `trace_rooms` → `build_floor_slabs` → `resolve_door_positions` → `cut_openings`
- **Intermediate Validation**: Use `inspect` after each step to verify `wall_solids`, `door_positions`, `walls_with_openings`, and `room_boundaries` exist
- **Submission Requirements**: Final inventory must include `floor_slabs`, `walls_with_openings`, and `room_boundaries` before calling `publish`
- **Dependency Enforcement**: Always call `build_floor_slabs` before publication; validate all required outputs (`floor_slabs`, `wall_solids`, `walls_with_openings`, `door_positions`) via `inspect` before `publish`
- **Failure Prevention**: Missing `wall_network` prevents room tracing; weld endpoints first to create required dependencies
- **Audit Trail**: Maintain explicit list of completed operations; skip non-essential steps (e.g., mosaic calibration) until walls_with_openings is complete

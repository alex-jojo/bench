---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Critical Workflow
1. **Initial Inventory Check**: Verify starting_stock contains `assembled_plan`, `metric_mosaic`, `room_boundaries`, `wall_axes`, `wall_footprints`, and `wall_network`
2. **Wall Processing Sequence**: Execute `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` to generate `walls_with_openings`
3. **Dependency Chains**: Follow `calibrate_mosaic` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs` for structural elements
4. **Pre-Submission Validation**: Confirm all 12 outputs (`assembled_plan`, `floor_slabs`, `metric_mosaic`, `room_boundaries`, `source_sheets`, `split_axes`, `wall_axes`, `wall_footprints`, `wall_network`, `wall_solids`, `door_positions`, `walls_with_openings`) are in `available_outputs` via `inspect` before publishing
5. **Critical Steps**: Never skip `weld_endpoints` (requires `split_intersections`) or `trace_rooms` (requires `wall_network`). Validate dependencies (e.g., `extrude_walls` needs `wall_footprints`, `cut_openings` needs `door_positions` and `wall_solids`) before each step

### Failure Prevention
- **Inventory Validation**: Always use `inspect` to confirm required outputs (e.g., `walls_with_openings`, `floor_slabs`, `assembled_plan`) exist before critical operations
- **Sequential Execution**: Do not skip tools implicitly needed for deliverables (e.g., `build_floor_slabs` requires `room_boundaries`)
- **Submission Criteria**: Only call `publish` when `walls_with_openings`, `floor_slabs`, and `assembled_plan` are confirmed in `available_outputs`
- **Dependency Enforcement**: Critical sequence: `calibrate_mosaic` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`


## New Section

## Critical Processing Sequence
1. Use `extrude_walls` to generate `wall_solids` from `wall_network`
2. Run `resolve_door_positions` with `room_boundaries` to create `door_positions`
3. Apply `cut_openings` to `wall_solids` using `door_positions` for `walls_with_openings`
4. Confirm all required outputs are in inventory before calling `publish`
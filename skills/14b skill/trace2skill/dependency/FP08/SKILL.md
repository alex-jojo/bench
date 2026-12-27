# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from work-order histories. Prioritize resolving door positions before cutting openings, validate inventory completeness before submission, and follow the public task/tool interface. Verify starting_stock contains assembled_plan, wall_footprints, wall_network, and room_boundaries when applicable. Follow sequential processing dependencies and confirm all required artifacts in available_outputs before final submission.


## Dependency Chain for Cut Openings
The `cut_openings` operation requires both:
- `wall_solids` (from `extrude_walls`)
- `door_positions` (from `resolve_door_positions`)
Do not attempt `cut_openings` until both prerequisites are confirmed in the inventory


## Critical Workflow Sequence
Follow this order when processing:
1. `weld_endpoints` → `build_wall_footprints` → `extrude_walls`
2. `trace_rooms` → `build_floor_slabs`
3. `resolve_door_positions` → `cut_openings`
4. Verify inventory contains `floor_slabs`, `walls_with_openings`, and all intermediate outputs before submitting


## Avoid Redundant Calibration

- Skip `calibrate_east_sheet` and `calibrate_west_sheet` if `assembled_plan` and `metric_mosaic` are already present in starting_stock.


## Stock Reuse Policy

- Always check starting_stock first. Use pre-existing `assembled_plan`, `metric_mosaic`, `split_axes`, and `wall_axes` without recalibration unless explicitly required by the task.
- Confirm `wall_solids` exists in starting_stock before using it as input for `cut_openings`.


## Prerequisite Workflows

1. **Calibration First**: Execute `calibrate_mosaic` on the assembled_plan before spatial analysis (e.g., resolve_door_positions). This establishes the coordinate system required for accurate positioning.
2. **Room Boundaries Prerequisite**: Always run `trace_rooms` to produce `room_boundaries` before executing `build_floor_slabs` or `resolve_door_positions`.
3. **Wall Network Sequence**: Follow this exact order for wall processing: `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `trace_rooms` → `resolve_door_positions` → `cut_openings`.


## Submission Discipline

- Only call `publish` when deliverables (e.g., `floor_slabs`, `walls_with_openings`) are explicitly listed in available_outputs.
- Use `inspect` to verify output availability if uncertain.
- Confirm all prerequisites (e.g., `room_boundaries`, `door_positions`) are in inventory before submission.


## Critical Validation Framework

1. **Inventory Inspection Mandate**: Use `inspect` to verify all deliverable components (e.g., floor_slabs, walls_with_openings) exist in available_outputs before `publish`. Confirm completeness through explicit checks, not assumptions.

2. **Dependency Validation**: Explicitly check required processing steps for target deliverables. For example, `door_positions` requires `resolve_door_positions`, which needs `wall_solids` from `extrude_walls`.

3. **Deliverable Requirements Mapping**: Align deliverables with prerequisites. Example: `complete_model` requires `floor_slabs` (via `build_floor_slabs`) and `walls_with_openings` (via `extrude_walls` → `resolve_door_positions` → `cut_openings`).

4. **Inventory Gap Prioritization**: Systematically check starting_stock and available_outputs for missing components. Address gaps like floor_slabs before irreversible actions.

5. **Workflow Relevance Guidelines**: Only execute steps directly contributing to the deliverable. Skip `trace_rooms` unless `room_boundaries` is required.


## Initial Inventory Confirmation

Check starting_stock for pre-assembled_plan, room_boundaries, wall_footprints, and wall_network to skip redundant calibration/stitching steps. Verify all required inputs are present before initiating processing.

## References

[Workflow Patterns](references/workflow-patterns.md): Detailed dependency chains for common deliverables

## File references/workflow-patterns.md

---
name: workflow-patterns
description: Critical dependency chains for common deliverables
---

# Workflow Pattern Reference

## walls_with_openings Production Path
**Required sequence**:
1. `build_wall_footprints` → produces `wall_footprints`
2. `extrude_walls` → requires `wall_footprints`, produces `wall_solids`
3. `resolve_door_positions` → requires `wall_solids`, produces `door_positions`
4. `cut_openings` → requires `wall_solids` and `door_positions`, produces `walls_with_openings`

**Critical warnings**:
- Never skip `extrude_walls` when `walls_with_openings` is the target
- `trace_rooms` is only needed when `room_boundaries` is a required output


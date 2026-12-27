---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing sequences from work-order histories. Follow the public task/tool interface, prioritizing validated workflows for output production and submission.


## Resource Efficiency Guidelines
- Reuse outputs from starting_stock (e.g., `assembled_plan` for wall-axis extraction)
- Execute only minimal dependency chains required for the target deliverable
- Avoid redundant processing (e.g., `split_intersections` only if wall_axes exist)


## Submission Verification Protocol
Only call `publish` when:
1. All required outputs (`floor_slabs`, `walls_with_openings`, `metric_mosaic` if calibrated) are in available_outputs
2. `episode_completed_operations` matches expected workflow
3. `inspect` confirms inventory completeness

## Failure Prevention Checklist
- [ ] Map deliverables to required components (e.g., `complete_model` needs `floor_slabs` + `walls_with_openings`)
- [ ] Run `inspect` before submission to identify missing dependencies
- [ ] Never assume outputs exist if not in starting_stock or produced by prior steps
- [ ] Avoid redundant steps like using `wall_footprints` as `wall_solids` substitutes


## Dependency Validation
- Use `inspect` to verify intermediate outputs (`split_axes`, `wall_network`, `door_positions`, `room_boundaries`, `wall_solids`) after each step
- Confirm `floor_slabs` and `walls_with_openings` in available_outputs before `publish`
- Follow tool-output relationships: `resolve_door_positions` → `door_positions`, `extrude_walls` → `wall_solids`
- Avoid assuming intermediates fulfill deliverable requirements (e.g., `wall_footprints` ≠ `wall_solids`)


## Critical Workflow Sequence
Follow this validated path:
1. `stitch_sheets` (requires east_metric/west_metric)
2. `extract_wall_axes` (uses assembled_plan)
3. `split_intersections` (processes wall_axes)
4. `weld_endpoints` (creates wall_network)
5. `resolve_door_positions` (requires wall_network)
6. `trace_rooms` (generates room_boundaries)
7. `build_floor_slabs` (requires room_boundaries)
8. `build_wall_footprints` → `extrude_walls` → `cut_openings` (for wall openings)

Never construct floor slabs before room boundary detection. Confirm 'assembled_plan' exists before wall-axis extraction.


## Initial Stock Check
Verify starting_stock contains 'assembled_plan' and 'wall_network' before calibration. If 'east_metric' is present, calibrate only west fragment; if 'west_metric' is present, calibrate only east fragment.

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Critical workflow requirements
- **Verify all deliverable outputs**: Confirm `floor_slabs`, `walls_with_openings`, `door_positions`, and `metric_mosaic` exist in inventory before `publish` using `inspect`.
- **Follow dependency chains**: Execute `build_wall_footprints` → `extrude_walls` → `cut_openings` for walls; `wall_axes` → `split_axes` → `resolve_door_positions` for door placement; `trace_rooms` → `build_floor_slabs` for flooring.
- **Prioritize core steps**: Complete `assembled_plan` calibration (`calibrate_mosaic`) first. Ensure `wall_solids` exists before `cut_openings` and `door_positions` are resolved before final submission.
- **Validate prerequisites**: Check inputs for each tool are present before execution. Use `inspect` after major operations (e.g., `extrude_walls`, `resolve_door_positions`).
- **Avoid redundancy**: Skip non-essential steps like `split_intersections` unless required. Reuse existing outputs and prevent repeated processing.


## New Section

## Critical Workflow Guidelines
1. **Inspect first**: Validate inventory state at key stages (e.g., before `publish` or tool execution) using `inspect`.
2. **Trace dependencies**: Map output chains backward from deliverables (e.g., `walls_with_openings` ← `cut_openings` ← `extrude_walls`).
3. **Execute in sequence**: Follow logical order: `calibrate_mosaic` → `trace_rooms` → `build_floor_slabs`; `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`.
4. **Prevent premature submission**: Ensure all deliverable-specific outputs (`assembled_plan`, `metric_mosaic`, `floor_slabs`, `walls_with_openings`, `door_positions`) are present before final steps.
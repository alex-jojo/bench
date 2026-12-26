# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Before executing any processing steps, verify required outputs using `inspect`. Confirm all deliverable components (e.g., `floor_slabs`, `wall_solids`, `walls_with_openings`) are present before publishing. Follow mandatory sequences: `extrude_walls` → `cut_openings` → `complete_model`. Use `inspect` to validate prerequisite relationships and remaining resources.

Always check starting_stock first. Use pre-existing outputs from the initial inventory to avoid redundant processing. Process tools in dependency order: `split_axes` → `weld_endpoints` → `extrude_walls` → `trace_rooms` → `build_floor_slabs`. Confirm all required outputs are present in the inventory before using the publish tool. Prioritize minimal core workflow: wall footprints → wall solids → walls with openings → publish. Avoid non-essential steps like calibrating sheets or extracting axes unless explicitly required by the target output.

See [workflow-patterns.md](references/workflow-patterns.md) for standard processing sequences and [dependency-checklist.md](references/dependency-checklist.md) for output relationships.



## Learning objective

## Validation Checkpoints
1. Confirm all required outputs (e.g., `door_positions`, `floor_slabs`) are in `available_outputs` before submission
2. Execute only processing steps directly contributing to the deliverable (e.g., `resolve_door_positions`, `extrude_walls`)
3. If outputs are missing, identify and run missing tools immediately
4. Cross-check against dependency lists in [dependency-checklist.md](references/dependency-checklist.md)
## Learning objective

## Critical Workflow Steps
1. **Fragment Calibration**: Run `calibrate_east_sheet` and `calibrate_west_sheet` before `stitch_sheets` to establish coordinate alignment.
2. **Wall Network Construction**: Execute `extract_wall_axes` → `split_intersections` → `weld_endpoints` sequentially to maintain data integrity.
3. **Structural Prioritization**: Build foundational elements first: `build_wall_footprints` → `extrude_walls` → `build_floor_slabs` before detail work like `resolve_door_positions`.
4. **Dependency Validation**: Confirm prerequisites (e.g., `wall_solids`, `room_boundaries`) before final operations. Use `inspect` to verify inventory completeness before submission.

### Starting Stock First
Use `assembled_plan`, `wall_axes`, and `source_sheets` directly from starting_stock. Avoid repeating calibration or stitching operations.

### Dependency Sequencing
Process tools in this order: `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `trace_rooms` → `build_floor_slabs` → `cut_openings`. This ensures geometric consistency and avoids structural errors in wall solids.

### Intermediate Output Reuse
Leverage pre-existing artifacts from starting_stock and previous operations (e.g., `split_axes`, `wall_network`, `room_boundaries`, `assembled_plan`) to minimize redundant calculations and preserve work units.

## File references/dependency-checklist.md

## Critical Output Dependencies
- `floor_slabs` requires `build_floor_slabs`
- `wall_solids` requires `extrude_walls`
- `walls_with_openings` requires `cut_openings` and `wall_solids`
- `complete_model` requires `floor_slabs`, `walls_with_openings`, and `door_positions`

## Pre-Publish Validation
1. Confirm all outputs in the task description are present
2. Verify prerequisite chains are complete
3. Use `inspect` to check remaining resources

## File references/workflow-patterns.md

## Wall Processing Workflow
1. Extrude walls to create solids (extrude_walls)
2. Resolve door positions (resolve_door_positions)
3. Cut openings using resolved positions (cut_openings)

Always validate inputs for each step before proceeding.


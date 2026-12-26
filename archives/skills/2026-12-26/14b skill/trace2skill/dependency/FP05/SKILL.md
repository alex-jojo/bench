---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from work-order histories. Apply these principles: prioritize existing inventory, follow wall construction sequence, and verify output completeness before submission.

## Dependency Verification
Before executing any operation, explicitly map the target output to its prerequisites. For example, walls_with_openings requires wall_solids and door_positions. Verify these dependencies are completed first using the inspect tool.

## Inventory Validation
Check available_outputs against required deliverables. Skip operations that do not directly contribute to the target output (e.g., trace_rooms is unnecessary for walls_with_openings).

## Critical Workflow Dependencies

### Calibrate Fragments Before Assembly
- Execute `calibrate_west_sheet` and `calibrate_east_sheet` before `stitch_sheets`
- Ensures spatial consistency for axis extraction and door positioning

### Process Axes Before Network Construction
- Complete `extract_wall_axes` → `split_intersections` → `weld_endpoints` before wall construction
- Provides precise geometric data for wall network formation

### Resolve Door Positions Before Cutting
- Use `resolve_door_positions` after `wall_network` is complete but before `cut_openings`
- Guarantees accurate opening placement relative to finalized geometry

### Leverage Room Boundaries for Structural Outputs
- Use `trace_rooms` output directly for `build_floor_slabs`
- Room boundaries provide precise enclosures eliminating post-slab calibration needs


## Key Workflow Steps

1. Inspect initial inventory for structural foundations (wall_axes, assembled_plan)
2. Process `split_intersections` → `weld_endpoints` to form wall_network
3. Use existing metrics without recalibration unless explicitly required
4. Resolve door positions (`resolve_door_positions`) immediately before cut_openings to ensure coordinate alignment
5. Build wall footprints (`build_wall_footprints`) → extrude walls (`extrude_walls`) → cut openings (`cut_openings`)
6. Verify all required artifacts exist via `inspect`
7. Submit with `publish` only when all dependencies are satisfied

## Inventory Inspection Checklist

- Verify `wall_axes` existence before extruding walls
- Confirm `assembled_plan` is present to avoid redundant stitching
- Check for `door_positions` dependency in `cut_openings`
- Validate `room_boundaries` before `build_floor_slabs`
- Ensure `walls_with_openings` is in available_outputs before submission
- Use `inspect` after major steps to track available_outputs
- Map full dependency chains for target deliverables

## Submission Validation

1. Only use `publish` when all required artifacts (e.g., floor_slabs, walls_with_openings) are confirmed in available_outputs via inspection.
2. Use `inspect` at key decision points: after completing major steps (e.g., floor slabs), before final submission.
3. Do not skip wall-solid generation (`extrude_walls`) even if wall footprints exist.
4. Follow processing order constraints: `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish`.
5. Validate submission prerequisites: Never call `publish` without confirming all target deliverables exist in the inventory via `inspect`.

## Structural Preprocessing Sequence

- Always follow: `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `resolve_door_positions` → `cut_openings`
- Ensures structural integrity and prevents layout errors in physical construction
- `split_intersections` → `weld_endpoints` → `build_wall_footprints` before `trace_rooms` to ensure coherent wall networks define spatial relationships
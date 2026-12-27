---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


- Explicitly validate deliverable dependencies (e.g., walls_with_openings requires extrude_walls + cut_openings)
- Verify all required outputs are present in available_outputs before calling `publish`
- Map deliverables to prerequisites (e.g., door_positions requires resolve_door_positions)
- Use `inspect` to confirm inventory completeness before final steps
- Maintain processing step awareness: walls_with_openings requires extrude_walls → cut_openings → walls_with_openings
- Cross-check required_output against available_outputs before submission
- Execute `build_floor_slabs` when `floor_slabs` is required
- Sequence `extrude_walls` → `cut_openings` to generate `walls_with_openings`
- Use `inspect` immediately before `publish` to validate dependencies
- Confirm starting_stock contains assembled_plan, metric_mosaic, and source_sheets
- Prioritize calibration (`calibrate_mosaic`) before structural operations
- Ensure `metric_mosaic` exists before wall axis extraction
- Skip redundant operations (e.g., avoid `trace_rooms` if `walls_with_openings` is the goal)


## Critical Workflow Requirements

1. **Initial State Verification**: Confirm starting_stock contains assembled_plan, metric_mosaic, and source_sheets. Validate target deliverable via required_output field.
2. **Calibration Priority**: Always execute `calibrate_mosaic` on assembled_plan before structural operations.
3. **Structural Processing Sequence**: Follow `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` for walls_with_openings. For floor slabs, follow `trace_rooms` → `build_floor_slabs` after walls_with_openings.
4. **Dependency Validation**: Ensure `metric_mosaic` exists before wall axis extraction, `wall_network` before door positioning, and `wall_solids` + `door_positions` before `cut_openings`.
5. **Submission Conditions**: Only call `publish` after confirming required_output in available_outputs via `inspect`. Verify walls_with_openings, metric_mosaic, and all target artifacts are present.
6. **Work Unit Efficiency**: Avoid redundant operations. Skip calibration steps if metrics are not needed. Prioritize door/wall processing over flooring steps.

## Pre-Submission Validation

Before using `publish`, verify:
1. All required outputs (e.g., floor_slabs, walls_with_openings) are in available_outputs
2. Dependencies are completed (e.g., build_floor_slabs → floor_slabs, extrude_walls → cut_openings → walls_with_openings)
3. Use `inspect` to confirm inventory matches deliverable requirements
4. Track available_outputs after each operation to ensure completeness
5. Never publish without explicit confirmation that all required artifacts exist
6. Ensure `room_boundaries` (from `trace_rooms`) and `floor_slabs` (from `build_floor_slabs`) are present if required

## Structural Processing Order

For wall-related processing, execute: `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`. Do not modify `wall_solids` before extrusion completes. Use `weld_endpoints` to create wall_network before door positioning. Avoid reprocessing `assembled_plan` or `split_axes` from starting_stock.

## Minimal Call Strategy

Complete the work order in 5 calls maximum. Reuse completed outputs and avoid redundant processing by validating intermediate outputs match expected artifacts. Confirm all required artifacts (walls_with_openings, floor_slabs, room_boundaries) are present via `inspect` before submission.
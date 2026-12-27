

```markdown
# Skill: Building and Calibrating Architectural Models

## Application Procedure
1. **Start with Available Outputs**: Begin with `starting_stock` and confirmed inventory. Reuse all previously generated outputs.
2. **Sequence of Operations**:
   - **Wall and Room Preparation**: 
     - `extract_wall_axes` → `wall_axes`
     - `split_intersections` → `split_axes`
     - `weld_endpoints` → `wall_network`
     - `extrude_walls` → `wall_solids`
     - `trace_rooms` → `room_boundaries`
   - **Floor and Wall Slab Generation**:
     - `build_floor_slabs` → `floor_slabs` (requires `room_boundaries`)
   - **Door and Opening Management**:
     - `resolve_door_positions` → `door_positions` (requires `wall_solids` and `room_boundaries`)
     - `cut_openings` → `walls_with_openings` (requires `wall_solids` and `door_positions`)
   - **Final Calibration and Assembly**:
     - `calibrate_mosaic` → `metric_mosaic` (if required for final calibration)
     - `stitch_sheets` → `assembled_plan` (if required for final assembly)
   - **Publish**: Use `publish` only when all required outputs (`floor_slabs`, `walls_with_openings`, `assembled_plan`, etc.) are confirmed in the inventory.

## Conditional Rules
1. **Required Output `door_positions`**:
   - Must be generated via `resolve_door_positions` (no other tool produces this output).
   - If `resolve_door_positions` is not called, publication fails (`task_success: false`).

2. **Required Output `walls_with_openings`**:
   - Must be generated via `cut_openings` (only tool that produces this output).
   - Requires prior steps: `extrude_walls` → `wall_solids`, `resolve_door_positions` → `door_positions`.
   - If `cut_openings` is not executed, publication fails.

3. **Required Output `floor_slabs`**:
   - Must be generated via `build_floor_slabs` (no other tool produces this output).
   - Requires prior steps: `trace_rooms` → `room_boundaries`, `weld_endpoints` → `wall_network`.
   - If `build_floor_slabs` is not called, publication fails.

4. **Calibration and Assembly**:
   - If `assembled_plan` is in `starting_stock`, `stitch_sheets` may be skipped unless final calibration is required.
   - If `metric_mosaic` is in `starting_stock`, `calibrate_mosaic` may be skipped unless final calibration is required.

5. **Single-Use Processing**:
   - Once a tool is executed, it cannot be repeated. Repeating completed tools voids the candidate.
   - All steps must be executed in order; skipping any step voids the candidate.

6. **Publication Validation**:
   - Use `publish` only when all artifacts (e.g., `floor_slabs`, `walls_with_openings`, `assembled_plan`) are confirmed in the inventory.
   - If any required output is missing, publication is rejected.

## Resolved Cases
- **Door Positions**: `resolve_door_positions` is the only tool to generate `door_positions`. Skipping it leads to failure.
- **Wall Openings**: `cut_openings` is the only tool to generate `walls_with_openings`. Skipping it leads to failure.
- **Floor Slabs**: `build_floor_slabs` is the only tool to generate `floor_slabs`. Skipping it leads to failure.
- **Calibration**: If `assembled_plan` and `metric_mosaic` are in `starting_stock`, calibration steps may be skipped unless required by the task.

## Unresolved Cases
- **Alternative Methods for Door Positions**: Could `door_positions` be inferred from `wall_network` or `room_boundaries` without `resolve_door_positions`? No tool supports this, and the trajectory explicitly uses `resolve_door_positions`.
- **Alternative Methods for Wall Openings**: Could `walls_with_openings` be derived from `wall_solids` without `cut_openings`? No tool supports this, and the trajectory explicitly uses `cut_openings`.
- **Alternative Methods for Floor Slabs**: Could `floor_slabs` be derived from `assembled_plan` or `metric_mosaic` without `build_floor_slabs`? No tool supports this, and the trajectory explicitly uses `build_floor_slabs`.

## Notes
- **Conflict Resolution**: If two rules appear to conflict (e.g., `cut_openings` vs. `stitch_sheets`), prioritize the step that directly produces the required output (e.g., `cut_openings` for `walls_with_openings`).
- **Error Handling**: If a tool fails (e.g., `resolve_door_positions` not called), the candidate is voided. Re-attempting untested steps is not allowed.
- **Generalization**: Generalize steps where possible (e.g., `split_intersections` may be used for axis refinement, but not required for all tasks).

This skill ensures compliance with the task rules, prioritizes required outputs, and handles dependencies and conflicts based on the provided sources.
```
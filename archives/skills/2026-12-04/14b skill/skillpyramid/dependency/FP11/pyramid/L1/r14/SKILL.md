---
name: dependency-fp11-r14
description: |
  Provisional Skill: Floor-Plan Model Assembly Sequence
---

### Provisional Skill: Floor-Plan Model Assembly Sequence

**Established Rules from Observations (Trajectory R14):**  
1. **Room Boundaries First**: `trace_rooms` must precede floor slab and wall footprint construction to define spatial boundaries.  
2. **Sequential Wall Development**:  
   - `build_wall_footprints` → `extrude_walls` (to generate `wall_solids`) → `resolve_door_positions` → `cut_openings` (requires `wall_solids`).  
3. **Final Assembly**: All intermediate outputs (`floor_slabs`, `walls_with_openings`, `room_boundaries`) must be confirmed before `publish`.  

**Untested Possibilities**:  
- Reordering `split_intersections` or `weld_endpoints` (not used here) might achieve equivalent results via alternative wall-network configurations.  
- `calibrate_mosaic` or `stitch_sheets` (unused in this trajectory) could potentially replace `assembled_plan` if fragments required calibration.  

**Ruled-Out Cases**:  
- Cutting openings (`cut_openings`) before extruding walls (`extrude_walls`) is invalid, as `wall_solids` (output of `extrude_walls`) is a required input for `cut_openings`.  
- Direct submission without `room_boundaries` or `walls_with_openings` is invalid (observed failure in other episodes).  

**Limitations**:  
This sequence applies to the given starting stock (`assembled_plan`, `split_axes`, etc.). Other instances with uncalibrated fragments or missing `wall_network` may require `stitch_sheets`, `calibrate_east_sheet`, or `weld_endpoints` first.

## Workflow
[reuse skill: generate-room-boundaries | when: room-boundary derivation needed | provides: room_boundaries]

1. Use `generate-room-boundaries` to produce `room_boundaries` via automated wall-network processing  
2. Proceed with `build_wall_footprints` → `extrude_walls` (to generate `wall_solids`) → `resolve_door_positions` → `cut_openings`  
3. Confirm `floor_slabs`, `walls_with_openings`, and `room_boundaries` before final `publish`

## Inputs / Expected Context
- `assembled_plan` (from stitch_sheets)
- `wall_axes` (from extract_wall_axes)
- `split_axes` (from split_intersections)

## Verification
Confirm `room_boundaries` exists in inventory after execution

## Constraints / Guardrails
- Requires valid wall geometry in `assembled_plan`
- Fails if wall network is incomplete or self-intersecting
- Cannot proceed without `split_axes` output

## Output
`room_boundaries` containing room polygon definitions

---
name: dependency-fp11-r11
description: |
  Provisional Skill: Floor Slab Workflow
---

### Provisional Skill: Floor Slab Workflow

**Supported Rule**:  
To deliver *floor_slabs* for enclosed rooms, **generate-room-boundaries** must be executed to produce *room_boundaries*, which are required by **build_floor_slabs**.  

**Applicability**:  
- Observed in trajectory *R11*: The steps `stitch_sheets` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` were valid but incomplete. The failure occurred when `resolve_door_positions` was called prematurely, likely due to missing dependencies (e.g., `wall_solids` from `extrude_walls`).  
- The required output *floor_slabs* depends on *room_boundaries*, which now requires `generate-room-boundaries` (replacing the prior incomplete sequence).  

**Unresolved Cases**:  
- **Untested possibility**: Could `resolve_door_positions` succeed if preceded by `extrude_walls` → `cut_openings`? Not confirmed here.  
- **Evidence rules out**: `resolve_door_positions` is unnecessary for *floor_slabs* (task failure in *R11* indicates it is not part of the minimal path).  

**Alternative Explanations**:  
- If the deliverable were *walls_with_openings*, `extrude_walls` → `resolve_door_positions` → `cut_openings` might be required. However, this is not the case here.  

**Cited Trajectory**:  
- *R11* (failed attempt): Steps 1–4 established valid preprocessing, but step 5 failed due to missing dependencies for `resolve_door_positions`.

## Workflow
1. Stitch drawing fragments into a common frame using `stitch_sheets`  
2. Extract wall axes from the assembled plan using `extract_wall_axes`  
3. [reuse skill: generate-room-boundaries | when: wall geometry is processed | provides: room_boundaries]  
4. Build floor slabs using `build_floor_slabs` (requires *room_boundaries*)  

## Verification
Confirm `room_boundaries` exists in inventory after executing `generate-room-boundaries`  

## Constraints / Guardrails
- Requires valid wall geometry in `assembled_plan`  
- Fails if wall network is incomplete or self-intersecting  
- Cannot proceed without `split_axes` output (via `generate-room-boundaries`)  
- `resolve_door_positions` remains unnecessary for *floor_slabs* delivery  

## Output
`floor_slabs` for enclosed rooms, dependent on *room_boundaries* generated via `generate-room-boundaries`

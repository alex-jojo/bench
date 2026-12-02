

```markdown
# Floor-Plan Construction Skill for FP04

## Application Procedure
1. **Initialize Inventory**: Confirm starting_stock includes `assembled_plan`, `metric_mosaic`, `split_axes`, `wall_network`, and `room_boundaries` (if applicable).
2. **Extrude Walls**: Use `extrude_walls` to generate `wall_solids` if not already present in inventory.
3. **Resolve Door Positions**: Execute `resolve_door_positions` only if `wall_network` and `room_boundaries` are available.
4. **Cut Openings**: Apply `cut_openings` to `wall_solids` using `door_positions` as input.
5. **Build Floor Slabs**: Use `build_floor_slabs` after `trace_rooms` (if room boundaries are not pre-existing).
6. **Publish**: Use `publish` only when `floor_slabs`, `walls_with_openings`, and all required artifacts are confirmed in inventory.

## Conditional Rules
- **Wall Openings Requirement**:  
  - `cut_openings` requires `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`).  
  - If `wall_solids` are missing, `extrude_walls` must precede `cut_openings`.  

- **Floor Slabs Dependency**:  
  - `build_floor_slabs` necessitates `room_boundaries` (from `trace_rooms`).  
  - If `room_boundaries` are absent, `trace_rooms` must be executed first.  

- **Door Position Resolution**:  
  - `resolve_door_positions` depends on `wall_network` (from `weld_endpoints`) and `room_boundaries` (from `trace_rooms`).  
  - Skipping these prerequisites invalidates `door_positions` and subsequent steps.  

- **Publication Validation**:  
  - `publish` is only valid when `floor_slabs`, `walls_with_openings`, and all starting_stock artifacts are confirmed.  
  - Missing `floor_slabs` or `walls_with_openings` directly causes publication rejection.  

## Unresolved Cases
- **Alternative Floor Slab Paths**:  
  - If `room_boundaries` are inferred from `split_axes` or `assembled_plan`, `trace_rooms` might be bypassed. However, this is untested and not validated in FP04.  

- **Tool Order Flexibility**:  
  - Could `resolve_door_positions` precede `extrude_walls` if `wall_solids` are pre-existing? Trajectory evidence rules this out, as `cut_openings` fails without `wall_solids`.  

- **Calibration Role**:  
  - The necessity of `calibrate_mosaic` or `stitch_sheets` is unclear. FP04’s starting_stock includes `assembled_plan`, making these tools optional.  

## Resolved Cases
- **Mandatory Steps**:  
  - `extrude_walls` → `resolve_door_positions` → `cut_openings` is required for `walls_with_openings`.  
  - `trace_rooms` → `build_floor_slabs` is required for `floor_slabs` if room boundaries are not pre-existing.  

- **Failed Scenarios**:  
  - Omitting `build_floor_slabs` or `cut_openings` leads to publication rejection (observed in R04, R07, R15).  
  - Skipping `resolve_door_positions` prevents `cut_openings` from executing (observed in R02, R06).  

## Notes
- **Inventory Management**: Reuse confirmed outputs; avoid repeating completed processing (e.g., re-extruding walls).  
- **Error Handling**: Failed actions (e.g., invalid tool calls) consume one call but do not reset the workflow.  
- **Tool Availability**: All tools are assumed available unless explicitly excluded by starting_stock or inventory constraints.  
``` 

This skill synthesizes all critical dependencies, prioritizes validated sequences, and explicitly notes unresolved ambiguities while ensuring alignment with FP04’s observed workflows.
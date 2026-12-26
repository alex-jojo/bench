# Complete Floor-Wall Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model with calibrated floor slabs, extruded walls, and resolved door openings using available fragments and network data.

## Possible Strategies
1. **Sequential Construction**: Build floor slabs from room boundaries, extrude wall footprints into solids, cut door openings using resolved positions, and validate all components for final publication.
2. **Dependency Management**: Ensure wall_network and door_positions are available from starting_stock to avoid redundant operations.
3. **Validation Check**: Confirm all required outputs (`floor_slabs`, `wall_solids`, `walls_with_openings`, `assembled_plan`) are present before finalizing.

## Retrieved Lessons
- **Wall Network Workflow**: Use `extract_wall_axes`, `split_intersections`, and `weld_endpoints` to form a wall network (already in starting_stock).  
- **Sequential Processing**: `build_floor_slabs` must precede `extrude_walls`, and `cut_openings` requires `wall_solids` and `door_positions`.  
- **Door Position Dependency**: `resolve_door_positions` is skipped since `door_positions` are already in starting_stock.  

## Execution Checklist
- **Confirm Floor Slabs**:  
  - Check if `floor_slabs` is in inventory. If not, execute `build_floor_slabs` (requires `room_boundaries` from starting_stock).  
- **Extrude Walls**:  
  - Verify `wall_solids` is available. If not, run `extrude_walls` (requires `wall_footprints` from starting_stock).  
- **Cut Door Openings**:  
  - Ensure `walls_with_openings` is present. If missing, perform `cut_openings` (requires `wall_solids` and `door_positions` from starting_stock).  
- **Final Validation**:  
  - Confirm `assembled_plan` (from starting_stock) and all components (`floor_slabs`, `walls_with_openings`) are in inventory.  
  - Execute `publish` only if all required outputs are confirmed.  

## Cautions
- **Avoid Redundancy**: Do not repeat `build_floor_slabs` or `extrude_walls` if their outputs are already present.  
- **Dependency Risks**: If `wall_solids` or `door_positions` are missing, the workflow will fail at `cut_openings`.  
- **Calibration Exclusion**: `calibrate_mosaic` is not required since `assembled_plan` is already in starting_stock.  
- **Resource Limits**: Use 3 work units (for `build_floor_slabs`, `extrude_walls`, `cut_openings`) and 1 call for `publish`, leaving 8 work units and 13 calls remaining.  

Current observations and environment feedback always override this skill.
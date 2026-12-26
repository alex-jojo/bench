

```markdown
# Skill: Complete Model Construction Workflow

## Application Procedure
1. **Inspect Inventory**: Use `inspect` to confirm available_outputs and remaining resources.  
2. **Sequential Processing**: Execute steps in the following order:  
   - `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `trace_rooms` → `build_floor_slabs` → `resolve_door_positions` → `cut_openings` → `publish`.  
3. **Validation**: Only invoke `publish` when all required outputs (`floor_slabs`, `walls_with_openings`, `room_boundaries`, `assembled_plan`, `metric_mosaic`) are confirmed in the inventory.  

## Conditional Rules
- **Wall Network Foundation**: `weld_endpoints` must precede `build_wall_footprints` to form `wall_network`.  
- **Extrusion Dependency**: `extrude_walls` requires `wall_footprints` and `wall_network` to generate `wall_solids`.  
- **Room Boundaries**: `trace_rooms` depends on `wall_solids` to define `room_boundaries`.  
- **Floor Integration**: `build_floor_slabs` must occur after walls and rooms are defined to avoid conflicts.  
- **Door Workflow**: `resolve_door_positions` and `cut_openings` require `wall_solids` and `door_positions` as inputs.  
- **Publication Trigger**: `publish` is only valid when all deliverables (`floor_slabs`, `walls_with_openings`, `room_boundaries`, `assembled_plan`, `metric_mosaic`) are present.  

## Unresolved Cases
- **Alternative Paths**:  
  - Could `trace_rooms` be omitted if room boundaries are inferred from `assembled_plan`? Evidence does not confirm this.  
  - Is `calibrate_mosaic` mandatory if `metric_mosaic` is already in starting_stock? Sources suggest it may be context-dependent.  
- **Tool Redundancy**:  
  - Steps like `stitch_sheets` or `split_intersections` are not tested in this workflow but may be required for other instances.  
- **Dependency Conflicts**:  
  - If `cut_openings` is executed without `resolve_door_positions`, the output `walls_with_openings` is invalid (per R11).  
  - Skipping `build_floor_slabs` invalidates `complete_model` (per R15).  

## Notes
- This workflow assumes starting_stock includes `assembled_plan`, `metric_mosaic`, `wall_axes`, and `wall_network`.  
- Single-instance evidence cannot confirm universal rules (e.g., `trace_rooms` may be optional in other contexts).  
- Repeating steps or using incomplete outputs permanently voids the candidate (per public task rules).  
```
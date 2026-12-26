# Complete Floor-Wall Model Construction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct a complete architectural model with floors, walls, and scheduled door openings by leveraging calibrated drawings and structural workflows.

## Possible Strategies
1. **Calibrate Fragments**: Use `calibrate_east_sheet` and `calibrate_west_sheet` to align fragments (if not already in starting_stock).  
2. **Extract Structural Elements**: Use `extract_wall_axes` → `split_intersections` → `weld_endpoints` to create a coherent wall network.  
3. **Build Foundations**: Execute `build_floor_slabs` and `build_wall_footprints` to establish base geometries.  
4. **Extrude Walls**: Generate full-height walls with `extrude_walls` to produce `wall_solids`.  
5. **Resolve Door Positions**: Use `resolve_door_positions` to determine opening locations.  
6. **Cut Openings**: Apply `cut_openings` to walls using resolved door positions.  
7. **Validate Completion**: Confirm all required outputs (`floor_slabs`, `walls_with_openings`) are present before submission.  

## Retrieved Lessons
- **Dependency-fp10-r19**: Ensure `build_floor_slabs` and `build_wall_footprints` precede `extrude_walls`.  
- **Dependency-fp10-r07**: `resolve_door_positions` is mandatory before `publish` to avoid invalidation.  
- **Dependency-fp10-r18**: `cut_openings` requires both `wall_solids` and `door_positions` as inputs.  
- **Dependency-fp10-r10**: Door position resolution and room tracing must precede floor/wall construction.  

## Execution Checklist
1. **Confirm Starting Stock**:  
   - Check `assembled_plan` and `source_sheets` are available (already in starting_stock).  
2. **Calibrate Fragments**:  
   - Execute `calibrate_east_sheet` and `calibrate_west_sheet` if `east_metric`/`west_metric` are missing.  
3. **Extract Wall Axes**:  
   - Run `extract_wall_axes` to generate `wall_axes`.  
4. **Process Wall Network**:  
   - Use `split_intersections` → `weld_endpoints` to create `split_axes` and `wall_network`.  
5. **Build Structural Components**:  
   - Execute `build_floor_slabs` → `build_wall_footprints` to produce `floor_slabs` and `wall_footprints`.  
6. **Extrude Walls**:  
   - Run `extrude_walls` to generate `wall_solids` from footprints.  
7. **Resolve Door Positions**:  
   - Use `resolve_door_positions` to determine `door_positions`.  
8. **Cut Openings**:  
   - Apply `cut_openings` with `wall_solids` and `door_positions` to create `walls_with_openings`.  
9. **Validate Outputs**:  
   - Confirm `floor_slabs` and `walls_with_openings` are in inventory.  
10. **Submit Model**:  
    - Use `publish` only when all required outputs (`floor_slabs`, `walls_with_openings`, `assembled_plan`) are confirmed.  

## Cautions
- **Work Unit Limits**: 12 work units are available; prioritize critical steps like `extrude_walls` and `cut_openings`.  
- **No Repeats**: Avoid redundant operations (e.g., recalibrating fragments already in starting_stock).  
- **Dependency Risks**: Missing `door_positions` or `wall_solids` will invalidate the model.  
- **Submission Requirements**: `publish` requires all components (`floor_slabs`, `walls_with_openings`, `assembled_plan`) to be present.  
- **Order Sensitivity**: `resolve_door_positions` must precede `cut_openings`; reverse order voids the candidate.  

Current observations and environment feedback always override this skill.
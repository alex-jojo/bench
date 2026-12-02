# Architectural Model Deliverable Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble calibrated drawing fragments with wall structures and door openings to produce a complete architectural model deliverable, ensuring all required artifacts (floor_slabs, wall_solids, door_positions, assembled_plan) are validated in the inventory.

## Possible Strategies
1. **Fragment Calibration**: Calibrate east/west fragments to align with the assembled_plan in starting_stock.  
2. **Wall Network Preparation**: Extract wall axes, split intersections, and weld endpoints to form a coherent wall network.  
3. **Wall Modeling**: Extrude walls into solids and resolve door positions using calibrated metrics.  
4. **Opening Integration**: Cut door openings in walls using resolved positions.  
5. **Floor Construction**: Build floor slabs based on room boundaries.  
6. **Final Validation**: Confirm all required outputs in the inventory before publishing.

## Retrieved Lessons
- **architectural-model-construction-pattern-workflow**: Sequential processing of fragments, axes, walls, and openings to validate deliverables.  
- **dependency-fp09-r14**: Wall model preparation sequence (split_intersections → weld_endpoints → resolve_door_positions → extrude_walls → cut_openings).  
- **dependency-fp09-r16**: Model assembly requires wall_network, wall_solids, and door_positions as prerequisites for publish.  
- **dependency-fp09-r18**: Successful trajectory includes build_floor_slabs, extrude_walls, and cut_openings in sequence.  

## Execution Checklist
1. **Calibrate Fragments**:  
   - Use `calibrate_east_sheet` and `calibrate_west_sheet` to align east/west fragments with the `assembled_plan` in starting_stock.  
2. **Extract Wall Axes**:  
   - Run `extract_wall_axes` to define wall axes across the plan.  
3. **Split Intersections**:  
   - Execute `split_intersections` to split axes at crossings.  
4. **Weld Endpoints**:  
   - Use `weld_endpoints` to join coincident endpoints into a wall network.  
5. **Extrude Walls**:  
   - Call `extrude_walls` to generate full-height wall solids (`wall_solids`).  
6. **Resolve Door Positions**:  
   - Run `resolve_door_positions` to locate openings in model coordinates.  
7. **Cut Openings**:  
   - Use `cut_openings` to create walls_with_openings using `door_positions`.  
8. **Build Floor Slabs**:  
   - Execute `build_floor_slabs` to generate floor_slabs based on room boundaries.  
9. **Validate Outputs**:  
   - Confirm `floor_slabs`, `walls_with_openings`, `assembled_plan`, and `room_boundaries` are in `available_outputs`.  
10. **Publish**:  
    - Use `publish` only when all required artifacts are confirmed in the inventory.  

## Cautions
- **Redundant Processing**: Avoid re-running already completed steps (e.g., `calibrate_east_sheet` if fragments are already aligned).  
- **Missing Inputs**: Ensure `wall_network`, `wall_axes`, and `room_boundaries` are present before initiating `extrude_walls` or `build_floor_slabs`.  
- **Resource Constraints**: Track work units (starting with 12) to avoid exceeding limits during multi-step operations.  
- **Order Sensitivity**: `resolve_door_positions` and `cut_openings` depend on `wall_solids` and `wall_network`; reordering may invalidate outputs.  
- **Starting Stock**: The `assembled_plan` in starting_stock may bypass `stitch_sheets`, but verify its validity before relying on it.  

Current observations and environment feedback always override this skill.
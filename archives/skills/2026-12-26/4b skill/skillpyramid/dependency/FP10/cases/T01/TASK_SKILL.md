# Sequential Floor-Plan Construction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct a complete floor-plan model with integrated walls, rooms, and scheduled door openings by following a hierarchical workflow that builds on intermediate outputs.

## Possible Strategies
1. **Fragment Calibration**: Calibrate east and west fragments to establish a common coordinate system.  
2. **Plan Stitching**: Register fragments into a unified plan using `stitch_sheets`.  
3. **Wall and Floor Construction**: Generate wall solids and floor slabs based on room boundaries.  
4. **Axis Processing**: Extract and split wall axes to define wall networks.  
5. **Opening Resolution**: Locate and cut scheduled door openings in model coordinates.  
6. **Final Validation**: Confirm all required outputs before publishing.

## Retrieved Lessons
- **Hierarchical Workflow**: Follow the sequence of `calibrate_east_sheet` → `stitch_sheets` → `trace_rooms` → `build_floor_slabs` → `extrude_walls` → `cut_openings` → `resolve_door_positions`.  
- **Resource Management**: Track work units and remaining calls to avoid exceeding limits.  
- **Single-Use Processing**: Do not repeat steps like `extrude_walls` or `cut_openings` once completed.  

## Execution Checklist
1. **Calibrate Fragments**:  
   - Use `calibrate_east_sheet` and `calibrate_west_sheet` to align east/west fragments.  
2. **Stitch Fragments**:  
   - Apply `stitch_sheets` to create `assembled_plan` (if not already in starting_stock).  
3. **Trace Rooms**:  
   - Run `trace_rooms` to generate `room_boundaries`.  
4. **Build Floors**:  
   - Execute `build_floor_slabs` to create floor slabs tied to room boundaries.  
5. **Extrude Walls**:  
   - Use `extrude_walls` to generate full-height wall solids (`wall_solids`).  
6. **Process Axes**:  
   - Run `extract_wall_axes` and `split_intersections` to define wall networks.  
7. **Resolve Doors**:  
   - Apply `resolve_door_positions` to locate door openings.  
8. **Cut Openings**:  
   - Use `cut_openings` to incorporate door openings into walls.  
9. **Publish**:  
   - Use `publish` only when all required outputs (`floor_slabs`, `wall_solids`, `walls_with_openings`, `door_positions`, `assembled_plan`) are confirmed in the inventory.  

## Cautions
- **Avoid Repeats**: Do not re-run `extrude_walls` or `cut_openings` after their outputs are consumed.  
- **Verify Inputs**: Ensure `wall_axes`, `room_boundaries`, and `wall_network` are available before proceeding.  
- **Resource Limits**: Monitor work units and remaining calls to avoid exceeding the allowed 12 work units.  
- **Inventory Checks**: Confirm all required outputs are present in the confirmed inventory before publishing.  

Current observations and environment feedback always override this skill.
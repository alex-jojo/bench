# Complete Floor-Plan Model Construction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct a complete architectural model with aligned floors, walls, and scheduled door openings using sequential processing of drawing fragments and structural components.

## Possible Strategies
1. Calibrate assembled drawing fragments for metric alignment
2. Construct wall network from axes and footprints
3. Extrude walls to create 3D solids
4. Define rooms and floor slabs
5. Resolve door positions and cut openings
6. Finalize model with publication

## Retrieved Lessons
- **Wall Network Construction**: Use `extract_wall_axes` → `split_intersections` → `weld_endpoints` to create coherent wall network (from dependency-fp08-r05)
- **Structural Assembly**: Extrude walls first (`extrude_walls`) before cutting openings (dependency-fp08-r20)
- **Door Integration**: Resolve door positions (`resolve_door_positions`) before cutting openings (dependency-fp08-r16)
- **Final Validation**: Confirm all required outputs (`floor_slabs`, `walls_with_openings`, `room_boundaries`) before publishing (sequential-processing-complete-floor-plan)

## Execution Checklist
1. **Calibration**  
   - Check if `metric_mosaic` exists (from `calibrate_mosaic` on `assembled_plan`)  
   - If missing, execute: `calibrate_mosaic` (requires `assembled_plan`)

2. **Wall Network Construction**  
   - Verify `wall_axes` exists (from `extract_wall_axes` on `assembled_plan`)  
   - Execute: `split_intersections` → `weld_endpoints` (requires `wall_axes`)  
   - Confirm `wall_network` is produced

3. **Wall Footprints & Solids**  
   - Execute: `build_wall_footprints` (requires `wall_network`)  
   - Execute: `extrude_walls` (requires `wall_footprints`)  
   - Confirm `wall_solids` is produced

4. **Room Boundaries & Floor Slabs**  
   - Execute: `trace_rooms` (requires `wall_solids`)  
   - Execute: `build_floor_slabs` (requires `room_boundaries` and `wall_footprints`)  
   - Confirm `room_boundaries` and `floor_slabs` are produced

5. **Door Openings**  
   - Execute: `resolve_door_positions` (requires `wall_solids`)  
   - Execute: `cut_openings` (requires `door_positions` and `wall_solids`)  
   - Confirm `walls_with_openings` is produced

6. **Final Publication**  
   - Use `publish` only when:  
     - `floor_slabs` exists  
     - `walls_with_openings` exists  
     - `room_boundaries` exists  
     - All work units (12) are available  

## Cautions
- **Dependency Order**: Wall extrusion (`extrude_walls`) must precede door openings (`cut_openings`)  
- **Resource Limits**: Monitor remaining work units (12 total) for processing steps  
- **Inventory Checks**: Verify all intermediate outputs exist before executing dependent operations  
- **Calibration Requirement**: Metric alignment (`metric_mosaic`) is prerequisite for accurate door positioning  
- **Submission Condition**: `publish` can only be used when all required outputs are confirmed in inventory  

Current observations and environment feedback always override this skill.
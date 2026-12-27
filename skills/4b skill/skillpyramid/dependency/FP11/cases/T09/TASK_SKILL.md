# Complete Floor and Wall Model Construction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete floor-plan model with room floors, full-height walls, and all scheduled door openings through sequential calibration, axis processing, and construction.

## Possible Strategies
1. **Calibrate Fragments**: Align east and west sheets using their respective calibration tools.  
2. **Stitch Sheets**: Combine fragments into a unified plan using `stitch_sheets`.  
3. **Process Wall Axes**: Extract and split axes to form a coherent wall network.  
4. **Construct Walls and Floors**: Build floor slabs and extrude walls to full height.  
5. **Resolve Door Positions**: Locate openings in model coordinates.  
6. **Cut Openings**: Modify walls to include scheduled door openings.  
7. **Publish**: Export the final model only after all artifacts are confirmed.  

## Retrieved Lessons
- **build_floor_slabs** is critical for floor slabs (dependency-fp11-r02).  
- **Sequential processing** (calibrate → stitch → axes → walls → doors → publish) ensures resource efficiency (floor-plan-construction-pattern-workflow).  
- **Avoid redundant steps**: Repeating calibrations or missing critical outputs voids the candidate (dependency-fp11-r19).  

## Execution Checklist
1. **Calibrate Fragments**  
   - Use `calibrate_east_sheet` (east_metric already in starting_stock).  
   - Use `calibrate_west_sheet` (west_metric available).  

2. **Stitch Sheets**  
   - Run `stitch_sheets` to produce `assembled_plan`.  

3. **Process Wall Axes**  
   - Extract wall axes: `extract_wall_axes` → `wall_axes`.  
   - Split intersections: `split_intersections` → `split_axes`.  

4. **Construct Walls and Floors**  
   - Build floor slabs: `build_floor_slabs` → `floor_slabs`.  
   - Extrude walls: `extrude_walls` → `wall_solids`.  

5. **Resolve Door Positions**  
   - Use `resolve_door_positions` → `door_positions`.  

6. **Cut Openings**  
   - Apply `cut_openings` to `wall_solids` → `walls_with_openings`.  

7. **Publish**  
   - Confirm `floor_slabs`, `walls_with_openings`, `door_positions`, and `assembled_plan` are in inventory.  
   - Execute `publish` only when all required outputs are confirmed.  

## Cautions
- **Avoid missing floor slabs** (`build_floor_slabs` is non-negotiable).  
- **Ensure door positions align** with `wall_solids` before cutting.  
- **Reuse starting_stock** (east_metric, source_sheets) to minimize work units.  
- **Do not repeat calibrations** (e.g., `calibrate_mosaic` is skipped).  
- **Check inventory** before publishing to prevent rejection.  

Current observations and environment feedback always override this skill.
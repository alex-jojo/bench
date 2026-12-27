# Complete Floor-Wall Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model of rooms, including floors, walls, and scheduled door openings, by sequentially processing source sheets and validating outputs against required artifacts.

## Possible Strategies
1. **Fragment Calibration**: Align east/west sheets using dedicated calibration tools.
2. **Fragment Stitching**: Combine calibrated fragments into a unified plan.
3. **Axis Processing**: Extract and split wall axes, then weld endpoints into a coherent network.
4. **Room Tracing**: Identify room boundaries from processed axes.
5. **Wall/Floor Construction**: Build floor slabs and extrude walls to full height.
6. **Door Positioning**: Resolve door openings in model coordinates.
7. **Final Validation**: Confirm all required outputs are present before publishing.

## Retrieved Lessons
- **Floor slabs are required** (`build_floor_slabs`) to fulfill the "complete_model" deliverable (dependency-fp11-r02).
- **Missing steps** (e.g., `build_floor_slabs`, `extrude_walls`) cause publish failures (dependency-fp11-r19).
- **Sequential processing** is critical: calibration → stitching → axis processing → wall construction → door positioning → validation (floor-plan-construction-pattern-workflow).

## Execution Checklist
1. **Calibrate fragments**:  
   - `calibrate_east_sheet` (produces `east_metric`)  
   - `calibrate_west_sheet` (produces `west_metric`)  

2. **Stitch fragments**:  
   - `stitch_sheets` (produces `assembled_plan`)  

3. **Process axes**:  
   - `extract_wall_axes` (produces `wall_axes`)  
   - `split_intersections` (produces `split_axes`)  
   - `weld_endpoints` (produces `wall_network`)  

4. **Trace rooms**:  
   - `trace_rooms` (produces `room_boundaries`)  

5. **Build floors and walls**:  
   - `build_floor_slabs` (produces `floor_slabs`)  
   - `extrude_walls` (produces `wall_solids`)  

6. **Resolve door openings**:  
   - `resolve_door_positions` (produces `door_positions`)  
   - `cut_openings` (produces `walls_with_openings`)  

7. **Validate and publish**:  
   - Confirm `floor_slabs`, `wall_solids`, `door_positions`, and `assembled_plan` are in inventory  
   - Invoke `publish` only when all required outputs are confirmed  

## Cautions
- **Single-use processing**: Do not repeat completed operations (e.g., `extrude_walls`).  
- **Inventory validation**: Check available_outputs after each step to avoid missing critical artifacts.  
- **Order dependency**: Wall construction (`build_floor_slabs`, `extrude_walls`) must precede door positioning.  
- **Starting stock reuse**: Use `assembled_plan` and `wall_network` from starting_stock to minimize redundant processing.  
- **Publish trigger**: Only use `publish` when all required outputs (`complete_model`) are confirmed in the inventory.  

Current observations and environment feedback always override this skill.
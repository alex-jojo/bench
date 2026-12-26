# Complete Floor-Wall Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete building model with walls, floor slabs, and door openings using fragmented data and calibration artifacts.

## Possible Strategies
1. Verify required outputs (floor_slabs, walls_with_openings, room_boundaries) are in inventory
2. Resolve door positions in wall network
3. Extrude wall footprints to full height
4. Cut door openings in wall solids
5. Build floor slabs from room boundaries
6. Calibrate assembled mosaic for final output

## Retrieved Lessons
- **Sequential Processing**: Use metric_mosaic for calibration (from sequential-floor-plan-assembly)
- **Wall Openings Workflow**: Cut openings after wall extrusion (from dependency-fp02-r06)
- **Door Position Integration**: Resolve door positions with wall network (from dependency-fp02-r01)

## Execution Checklist
1. **Verify Inventory**: Confirm floor_slabs, walls_with_openings, and room_boundaries are available  
   - If missing, proceed with:  
     - `extrude_walls` (requires wall_footprints from starting_stock)  
     - `cut_openings` (requires door_positions from starting_stock and wall_solids)  
     - `build_floor_slabs` (requires room_boundaries from starting_stock)  

2. **Resolve Door Positions**:  
   - Use `resolve_door_positions` with wall_network (from starting_stock) to validate door placements  

3. **Extrude Walls**:  
   - Execute `extrude_walls` to generate wall_solids from wall_footprints (starting_stock)  

4. **Cut Openings**:  
   - Run `cut_openings` with door_positions (starting_stock) and wall_solids  

5. **Build Floors**:  
   - Use `build_floor_slabs` with room_boundaries (starting_stock)  

6. **Final Calibration**:  
   - Confirm metric_mosaic (starting_stock) is calibrated  

7. **Publish**:  
   - Use `publish` when all required outputs (floor_slabs, walls_with_openings, room_boundaries) are confirmed  

## Cautions
- Do not repeat completed operations (e.g., wall_footprints already in starting_stock)
- Ensure wall_network and door_positions are present before resolving positions
- Verify all required outputs are in inventory before final submission
- Work units are limited (12 available), prioritize critical steps first
- Cannot skip calibration or door position resolution even if outputs appear in starting_stock

Current observations and environment feedback always override this skill.
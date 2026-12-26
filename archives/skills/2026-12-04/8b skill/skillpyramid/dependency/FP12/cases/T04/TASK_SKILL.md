# Wall Openings with Door Positions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce `walls_with_openings` by sequentially extruding walls, resolving door positions, and cutting openings using shared capabilities.

## Possible Strategies
1. **Wall Extrusion First**: Generate `wall_solids` via `extrude_walls` to enable door position resolution.  
2. **Door Positioning**: Use `resolve_door_positions` with `wall_solids` to determine opening coordinates.  
3. **Cut Openings**: Apply `cut_openings` to create scheduled openings using resolved door positions.  

## Retrieved Lessons
- **dependency-fp12-r18**: Door positioning must follow wall extrusion to ensure accurate coordinates.  
- **dependency-fp12-r02**: `cut_openings` requires both `wall_solids` and `door_positions` as prerequisites.  
- **dependency-fp12-r11**: `resolve_door_positions` is a critical prerequisite for `cut_openings` and cannot be bypassed.  

## Execution Checklist
- **Step 1: Verify Wall Solids**  
  - Inspect available_outputs. If `wall_solids` is missing, execute `extrude_walls` (requires `wall_footprints` from starting stock).  
- **Step 2: Resolve Door Positions**  
  - Execute `resolve_door_positions` with `wall_solids` to generate `door_positions`.  
- **Step 3: Cut Openings**  
  - Run `cut_openings` using `wall_solids` and `door_positions` to produce `walls_with_openings`.  
- **Step 4: Finalize**  
  - Confirm `walls_with_openings` is in available_outputs. Use `publish` to submit the deliverable.  

## Cautions
- **Prerequisites**: `wall_solids` and `door_positions` are mandatory; missing inputs void the candidate.  
- **Work Units**: Allocate 3 units for extrusion, 2 for door resolution, and 3 for cutting (total 8 units).  
- **Call Management**: Ensure 14 calls suffice for sequential operations (inspect, extrude, resolve, cut, publish).  
- **Order Sensitivity**: Repeating steps or missing prerequisites (e.g., using `split_intersections` before extrusion) causes irreversible failure.  

Current observations and environment feedback always override this skill.
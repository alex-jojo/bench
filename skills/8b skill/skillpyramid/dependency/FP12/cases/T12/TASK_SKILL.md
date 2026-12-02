# Complete Architectural Model with Door Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model with floors, walls, and all scheduled door openings using validated structural elements and spatial data.

## Possible Strategies
1. **Validate Starting Stock**: Confirm presence of `wall_network`, `room_boundaries`, and `door_positions` from starting_stock.
2. **Generate Wall Solids**: If `wall_solids` are missing, extrude walls from `wall_network` to create full-height solids.
3. **Integrate Door Openings**: Use existing `door_positions` to cut openings in `wall_solids`, producing `walls_with_openings`.
4. **Construct Floors**: Build floor slabs using `room_boundaries` and door position data for accurate placement.
5. **Final Validation**: Ensure all required outputs (`walls_with_openings`, `floor_slabs`, `room_boundaries`) are confirmed in inventory before submission.

## Retrieved Lessons
- **Dependency-fp12-r17**: Use pre-resolved `door_positions` for accurate opening placement, avoiding redundant `resolve_door_positions` if positions are already available.
- **Dependency-fp12-r18**: Prioritize `build_wall_footprints` → `extrude_walls` → `cut_openings` sequence if `wall_solids` are missing, ensuring structural alignment.
- **Dependency-fp12-r10**: Validate `wall_network` and `room_boundaries` before floor and wall construction to prevent geometry conflicts.
- **Dependency-fp12-r15**: Leverage existing `door_positions` to streamline `build_floor_slabs` without re-solving door placements.

## Execution Checklist
- **Confirm Starting Stock**:  
  - Check `wall_network`, `room_boundaries`, and `door_positions` are in `available_outputs`.  
  - If `wall_solids` are missing, execute `extrude_walls` to generate them.  
- **Process Wall Openings**:  
  - If `walls_with_openings` is missing, run `cut_openings` using `wall_solids` and `door_positions`.  
- **Construct Floors**:  
  - Execute `build_floor_slabs` with `room_boundaries` and door position data for slab placement.  
- **Final Validation**:  
  - Use `inspect` to confirm `walls_with_openings`, `floor_slabs`, and `room_boundaries` are present.  
  - Ensure work_units remain sufficient for publication.  
- **Submit Model**:  
  - Execute `publish` only when all required outputs are confirmed in inventory.

## Cautions
- **Avoid Redundancy**: Do not re-execute `resolve_door_positions` if `door_positions` are already in starting_stock.  
- **Geometry Alignment**: Ensure `wall_network` is validated before extrusion to prevent structural inconsistencies.  
- **Resource Management**: Monitor work_units; `extrude_walls` and `cut_openings` consume significant resources.  
- **Order Dependency**: `walls_with_openings` must be finalized before `publish` to meet deliverable requirements.  

Current observations and environment feedback always override this skill.
# Complete Floor and Wall Model

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model of rooms with floors and walls, incorporating all scheduled door openings using available drawing fragments and required processing.

## Possible Strategies
1. **Generate floor slabs** to finalize floor structures.  
2. **Create walls with openings** by extruding walls and cutting scheduled door openings.  
3. **Integrate with existing plan components** (e.g., `assembled_plan`, `metric_mosaic`) to ensure alignment.  

## Retrieved Lessons
- **Axis integration** (dependency-fp06-r14): Use `split_axes` and `wall_axes` to define wall relationships.  
- **Model assembly** (dependency-fp06-r09): Combine wall solids, floor slabs, and door positions to meet deliverable requirements.  
- **Opening processing** (dependency-fp06-r20): Cut openings in wall solids to generate `walls_with_openings`.  
- **Floor slab necessity** (dependency-fp06-r03): Explicitly call `build_floor_slabs` if `floor_slabs` are not pre-existing in the starting stock.  

## Execution Checklist
1. **Build floor slabs** (`build_floor_slabs`) to produce `floor_slabs`.  
2. **Extrude walls** (`extrude_walls`) to generate `wall_solids`.  
3. **Cut openings** (`cut_openings`) using `wall_solids` to create `walls_with_openings`.  
4. **Publish** (`publish`) once all required artifacts (`floor_slabs`, `walls_with_openings`, `assembled_plan`, `metric_mosaic`) are confirmed in the inventory.  

## Cautions
- Avoid redundant calibrations (e.g., `calibrate_east_sheet`, `calibrate_west_sheet`) if `metric_mosaic` is already in the starting stock.  
- Ensure `door_positions` align with `wall_solids` before cutting openings.  
- Verify that all required outputs are confirmed in the inventory before calling `publish`.  

Current observations and environment feedback always override this skill.
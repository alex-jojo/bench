# Deliver Walls with Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Complete the work order by generating walls_with_openings through extrusion, door position resolution, and opening cuts, using the provided assembled_plan and source_sheets.

## Possible Strategies
1. **Extrude walls** from assembled_plan to create wall_solids.
2. **Resolve door positions** to identify openings in model coordinates.
3. **Cut openings** in wall_solids using resolved door positions.
4. **Publish** the final output once all artifacts are confirmed.

## Retrieved Lessons
- **dependency-fp06-r11**: Validates the sequence `split_intersections → weld_endpoints → build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings` for producing walls_with_openings.
- **dependency-fp06-r10**: Confirms that `resolve_door_positions` must precede `cut_openings` to ensure accurate openings.
- **dependency-fp06-r17**: Highlights the necessity of `assembled_plan` as a starting point for wall extrusion.

## Execution Checklist
1. **Extrude walls**: Use `extrude_walls` with `assembled_plan` to generate `wall_solids`.  
   - **Input**: `assembled_plan` (available in starting_stock).  
   - **Output**: `wall_solids`.  

2. **Resolve door positions**: Apply `resolve_door_positions` to locate openings in `wall_solids`.  
   - **Input**: `wall_solids` (from Step 1).  
   - **Output**: `door_positions`.  

3. **Cut openings**: Execute `cut_openings` using `wall_solids` and `door_positions` to produce `walls_with_openings`.  
   - **Input**: `wall_solids` (from Step 1), `door_positions` (from Step 2).  
   - **Output**: `walls_with_openings`.  

4. **Publish**: Call `publish` only when `walls_with_openings` is confirmed in the inventory.  
   - **Input**: `walls_with_openings` (from Step 3).  
   - **Output**: Final deliverable confirmed.  

## Cautions
- **No prior cuts**: Ensure `cut_openings` has not been executed previously, as it is single-use.  
- **Verify wall_solids**: Confirm `wall_solids` are available before proceeding to cutting.  
- **Resource limits**: Monitor work units and calls to avoid exceeding the allocated resources (`work_units=12`, `remaining_calls=14`).  
- **Inventory checks**: Always use the latest confirmed inventory (`available_outputs`) for subsequent steps.  

Current observations and environment feedback always override this skill.
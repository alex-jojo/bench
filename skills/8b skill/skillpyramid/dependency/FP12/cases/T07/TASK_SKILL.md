# Cut Walls with Openings Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `walls_with_openings` by resolving door positions, extruding wall footprints into solids, and cutting openings using resolved positions.

## Possible Strategies
1. **Extrude Walls:** Use `build_wall_footprints` → `extrude_walls` to create `wall_solids` from footprints.
2. **Resolve Door Positions:** Call `resolve_door_positions` after wall extrusion to determine opening locations.
3. **Cut Openings:** Apply `cut_openings` with `wall_solids` and `door_positions` to produce `walls_with_openings`.

## Retrieved Lessons
- **Dependency Chain:** `cut_openings` requires `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`).  
- **Order Matters:** `resolve_door_positions` must precede `cut_openings` to ensure accurate opening placement.  
- **Starting Stock:** `assembled_plan` and `source_sheets` are prerequisites but do not replace steps like `build_wall_footprints`.  

## Execution Checklist
1. **Check Inventory:** Confirm `assembled_plan` and `source_sheets` are available (starting stock).  
2. **Build Wall Footprints:** If `wall_footprints` are missing, execute `build_wall_footprints`.  
3. **Extrude Walls:** Run `extrude_walls` to generate `wall_solids` (required for door positioning).  
4. **Resolve Door Positions:** Use `resolve_door_positions` with `wall_solids` to produce `door_positions`.  
5. **Cut Openings:** Apply `cut_openings` using `wall_solids` and `door_positions` to create `walls_with_openings`.  
6. **Submit:** Once `walls_with_openings` is in `available_outputs`, use `publish` to finalize the deliverable.  

## Cautions
- **No Repeats:** Avoid reusing `build_wall_footprints` or `extrude_walls` if their outputs already exist.  
- **Dependency Checks:** Ensure `wall_solids` is available before calling `resolve_door_positions`.  
- **Inventory Limits:** Monitor `work_units` (12 available) and `remaining_calls` (14) to avoid exceeding resources.  
- **Order Sensitivity:** Skipping `resolve_door_positions` will prevent `cut_openings` from executing.  

Current observations and environment feedback always override this skill.
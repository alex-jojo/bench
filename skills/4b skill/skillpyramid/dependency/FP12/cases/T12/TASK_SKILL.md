# Complete Floor-Plan Model

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the complete architectural model by producing floor slabs, full-height walls, and integrating scheduled door openings using pre-located positions.

## Possible Strategies
1. **Floor Slab Generation**: Use `build_floor_slabs` if `floor_slabs` is missing from the inventory.  
2. **Wall Construction**: Extrude wall footprints into full-height solids using `extrude_walls`.  
3. **Door Integration**: Cut scheduled openings in walls using `cut_openings` with pre-located `door_positions`.  
4. **Final Validation**: Confirm all required outputs (`floor_slabs`, `wall_solids`, `walls_with_openings`, `assembled_plan`) are present before publishing.

## Retrieved Lessons
- **Floor Slabs**: Explicitly invoke `build_floor_slabs` to generate `floor_slabs` when missing (dependency-fp12-r16).  
- **Wall Solids**: Use `extrude_walls` on `wall_footprints` to create `wall_solids` (dependency-fp12-r04).  
- **Door Openings**: Apply `cut_openings` with `door_positions` to create `walls_with_openings` (resolve-door-positions).  
- **Final Export**: Use `publish` only after all required artifacts are confirmed (dependency-fp12-r10).

## Execution Checklist
1. **Check Inventory**: Verify `floor_slabs` is present. If missing, run `build_floor_slabs`.  
2. **Extrude Walls**: Execute `extrude_walls` to generate `wall_solids` from `wall_footprints`.  
3. **Cut Door Openings**: Use `cut_openings` with `door_positions` to create `walls_with_openings`.  
4. **Validate Outputs**: Confirm `floor_slabs`, `wall_solids`, `walls_with_openings`, and `assembled_plan` are in the confirmed inventory.  
5. **Publish**: Execute `publish` to export the complete model deliverable.

## Cautions
- **Avoid Redundancy**: Do not re-run `build_floor_slabs` or `extrude_walls` if their outputs are already confirmed.  
- **Door Alignment**: Ensure `door_positions` are correctly aligned with `wall_solids` before cutting openings.  
- **Resource Constraints**: Monitor work units and release candidates to avoid exceeding limits.  
- **Inventory Dependency**: Rely on starting stock (`assembled_plan`, `metric_mosaic`, etc.) for downstream processing unless explicitly missing.  

Current observations and environment feedback always override this skill.
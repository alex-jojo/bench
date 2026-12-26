# Assemble Complete Floor-Plan Model  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Generate a complete floor-plan model (`complete_model`) by constructing room floors and walls with scheduled door openings, reusing a pre-prepared structural base.  

## Possible Strategies  
1. Reuse the structural base (`assembled_plan`, `split_axes`) from starting_stock.  
2. Extrude walls to create `wall_solids`, then cut openings using `door_positions` to produce `walls_with_openings`.  
3. Construct `floor_slabs` using `room_boundaries` from starting_stock.  
4. Confirm all required outputs are present before publishing.  

## Retrieved Lessons  
- **process-structural-axes**: Structural calibration and axis processing for base preparation ensure foundational layout coherence.  
- **dependency-fp09-r17**: Wall model assembly requires `extrude_walls` → `resolve_door_positions` → `cut_openings` sequence.  
- **dependency-fp09-r16**: Floor slabs depend on `trace_rooms` for `room_boundaries`, but these are already present in starting_stock.  
- **dependency-fp09-r09**: Final publication requires both `floor_slabs` and `walls_with_openings` in confirmed inventory.  

## Execution Checklist  
1. **Verify structural base completeness**: Confirm `assembled_plan`, `split_axes`, `door_positions`, and `room_boundaries` are in starting_stock.  
2. **Generate wall solids**: Use `extrude_walls` (requires `wall_footprints` from starting_stock) to produce `wall_solids`.  
3. **Cut wall openings**: Use `cut_openings` with `wall_solids` and `door_positions` to generate `walls_with_openings`.  
4. **Construct floor slabs**: Use `build_floor_slabs` (requires `room_boundaries` from starting_stock) to produce `floor_slabs`.  
5. **Publish model**: Use `publish` only when both `floor_slabs` and `walls_with_openings` are confirmed in inventory.  

## Cautions  
- Do not re-execute `calibrate_east_sheet`, `calibrate_west_sheet`, or `stitch_sheets`—these are already completed in starting_stock.  
- Ensure `extrude_walls` and `cut_openings` are executed in sequence; skipping `extrude_walls` voids the candidate.  
- Monitor `work_units` (12 available) to avoid exhausting resources during extrusion or cutting.  
- If `wall_solids` or `floor_slabs` are missing, inspect inventory to confirm prior steps succeeded.  

Current observations and environment feedback always override this skill.
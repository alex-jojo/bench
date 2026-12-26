# Assemble Complete Floorplan Model

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate a complete floorplan model (`complete_model`) with walls, floors, and scheduled door openings by sequentially processing source sheets, extruding walls, resolving door positions, cutting openings, and building floors.

## Possible Strategies
1. **Calibrate Plan Fragments**: Use `stitch_sheets` to assemble `assembled_plan` from source sheets.  
2. **Process Wall Geometry**: Extract wall axes (`extract_wall_axes`), split intersections (`split_intersections`), and weld endpoints (`weld_endpoints`) to form `wall_network`.  
3. **Extrude Walls**: Use `extrude_walls` with `wall_footprints` to create `wall_solids`.  
4. **Resolve Door Positions**: Apply `resolve_door_positions` to determine `door_positions` for openings.  
5. **Cut Openings**: Execute `cut_openings` with `wall_solids` and `door_positions` to produce `walls_with_openings`.  
6. **Build Floors**: Run `build_floor_slabs` after walls are fully processed to create `floor_slabs`.  
7. **Verify Completeness**: Confirm all required outputs (`walls_with_openings`, `floor_slabs`, `assembled_plan`) are present before submission.  

## Retrieved Lessons
- **Wall Openings Dependency** (from `create-walls-with-openings`): `cut_openings` requires prior `resolve_door_positions` and valid `wall_network`.  
- **Sequential Assembly** (from `dependency-fp02-r20`): `build_floor_slabs` must follow `extrude_walls` and precede `publish`.  
- **Floor Slabs Timing** (from `dependency-fp02-r08`): `floor_slabs` are critical for `complete_model` and must be built after wall extrusion.  

## Execution Checklist
1. **Calibrate Fragments**:  
   - Use `stitch_sheets` to produce `assembled_plan` from `source_sheets`.  
   - Validate `assembled_plan` is in inventory.  

2. **Process Wall Geometry**:  
   - Execute `extract_wall_axes` → `split_intersections` → `weld_endpoints` to generate `wall_network`.  
   - Ensure `wall_network` is confirmed.  

3. **Extrude Walls**:  
   - Run `build_wall_footprints` → `extrude_walls` to create `wall_solids`.  
   - Verify `wall_solids` exists.  

4. **Resolve Door Positions**:  
   - Apply `resolve_door_positions` using `wall_network` to produce `door_positions`.  
   - Confirm `door_positions` is available.  

5. **Cut Openings**:  
   - Execute `cut_openings` with `wall_solids` and `door_positions` to generate `walls_with_openings`.  
   - Validate `walls_with_openings` is in inventory.  

6. **Build Floors**:  
   - Run `build_floor_slabs` after walls are processed.  
   - Ensure `floor_slabs` is confirmed.  

7. **Submit Model**:  
   - Use `publish` only when `walls_with_openings`, `floor_slabs`, and `assembled_plan` are all present.  
   - Confirm remaining work units (≥0) before submission.  

## Cautions
- **Strict Sequencing**: Skipping steps (e.g., omitting `split_intersections`/`weld_endpoints`) invalidates `wall_network` and breaks downstream steps.  
- **Resource Limits**: Monitor work units during `extrude_walls` (costs 1 unit) and `build_floor_slabs` (costs 1 unit).  
- **No Parallel Processing**: Steps must execute in order; no reordering allowed.  
- **Critical Outputs**: Missing `walls_with_openings` or `floor_slabs` prevents `publish` and invalidates the model.  

Current observations and environment feedback always override this skill.
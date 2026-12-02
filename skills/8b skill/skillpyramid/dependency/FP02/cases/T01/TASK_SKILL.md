# Complete Floor-Plan Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model with room floors and walls, including all scheduled door openings, using sequential processing from source drawings.

## Possible Strategies
1. Calibrate east/west fragments for alignment
2. Extrude wall footprints into 3D solids
3. Resolve door positions in model coordinates
4. Cut openings into wall solids
5. Trace room boundaries for floor slab placement
6. Build final floor slabs
7. Verify all required outputs before submission

## Retrieved Lessons
- **Floor Slab Necessity**: `build_floor_slabs` is required for complete_model (dependency-fp02-r16, r08)
- **Sequential Processing**: Wall construction must precede door openings (dependency-fp02-r20, r12)
- **Opening Dependency**: `cut_openings` requires prior wall solids and door positions (dependency-fp02-r03)

## Execution Checklist
1. **Calibrate Fragments**  
   - Use `calibrate_east_sheet` and `calibrate_west_sheet`  
   - Check for `east_metric` and `west_metric` in inventory  
   - Execute `stitch_sheets` to produce `assembled_plan`  

2. **Construct Wall Solids**  
   - Run `build_wall_footprints` for `wall_footprints`  
   - Execute `extrude_walls` to generate `wall_solids`  
   - Verify `wall_solids` exists via `inspect`  

3. **Resolve Door Openings**  
   - Use `resolve_door_positions` to create `door_positions`  
   - Execute `cut_openings` with `door_positions` to produce `walls_with_openings`  
   - Confirm `walls_with_openings` via `inspect`  

4. **Trace Room Boundaries**  
   - Run `trace_rooms` to generate `room_boundaries`  
   - Validate `room_boundaries` exists in inventory  

5. **Build Floor Slabs**  
   - Execute `build_floor_slabs` to create `floor_slabs`  
   - Confirm `floor_slabs` via `inspect`  

6. **Final Verification**  
   - Check inventory contains: `floor_slabs`, `wall_solids`, `walls_with_openings`, `room_boundaries`  
   - Use `inspect` to confirm all required outputs are present  

7. **Submit Model**  
   - Execute `publish` only when all artifacts are confirmed in inventory  

## Cautions
- Resource limits (12 work units, 14 calls) require prioritization of critical steps
- Incorrect processing order causes irreversible failures (e.g., publishing without floor slabs)
- Verify all outputs via `inspect` before proceeding to next steps
- Do not repeat completed operations or use missing inputs

Current observations and environment feedback always override this skill.
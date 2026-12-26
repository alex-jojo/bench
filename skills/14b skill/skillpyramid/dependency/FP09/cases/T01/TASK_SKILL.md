# Floor-Plan Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Structural modeling of floor-plan deliverables requiring `floor_slabs`, `walls_with_openings`, and `complete_model` outputs from fragmented input data.

## Possible Strategies
Follow the structural dependency sequence: calibrate fragments → assemble plan → build wall network → trace rooms → generate structural components → verify door positions → finalize model.

## Retrieved Lessons
- Structural dependency sequencing requires calibrating fragments before axis extraction (model-assembly-structural-workflow)
- Door positioning must precede wall cutting (dependency-fp09-r08)
- Model completion verification needs all structural components confirmed (dependency-fp09-r09)
- Wall construction requires resolving door positions before cutting openings (dependency-fp09-r05)

## Execution Checklist
1. **Calibrate source fragments**  
   - Use `calibrate_east_sheet` and `calibrate_west_sheet` to produce `east_metric` and `west_metric` if not in starting_stock

2. **Assemble drawing**  
   - Use `stitch_sheets` to combine fragments into `assembled_plan`

3. **Build wall network**  
   - Run `extract_wall_axes` → `split_intersections` → `weld_endpoints` to create `wall_network`

4. **Define room boundaries**  
   - Use `trace_rooms` to generate `room_boundaries` from the wall network

5. **Construct floor slabs**  
   - Execute `build_floor_slabs` using `room_boundaries`

6. **Prepare wall geometry**  
   - Run `extrude_walls` to create `wall_solids`

7. **Position door openings**  
   - Use `resolve_door_positions` to align openings with model coordinates

8. **Cut openings in walls**  
   - Execute `cut_openings` on `wall_solids` to produce `walls_with_openings`

9. **Verify completion**  
   - Confirm `floor_slabs`, `walls_with_openings`, and `metric_mosaic` are in inventory  
   - Use `publish` only when all required artifacts are confirmed

## Cautions
- Cannot repeat completed operations (e.g., re-running `build_floor_slabs` voids the workflow)
- Door positioning requires complete `wall_solids` geometry
- Calibration steps (`stitch_sheets`, `calibrate_*`) must precede structural component generation
- Publication fails if `walls_with_openings` or `floor_slabs` are missing
- Starting_stock source_sheets must be used as base input

Current observations and environment feedback always override this skill.
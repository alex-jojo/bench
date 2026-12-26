# Assemble Complete Floor Plan

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model by integrating floor slabs, wall structures, and scheduled door openings from source sheets, ensuring all required outputs are confirmed in inventory.

## Possible Strategies
1. Calibrate east and west fragments to establish a common frame.
2. Stitch fragments into an assembled plan using metric calibration.
3. Build floor slabs and wall footprints based on room boundaries.
4. Extrude walls to create full-height solids.
5. Resolve door positions in model coordinates.
6. Cut openings in wall solids to create walls_with_openings.
7. Publish the complete model once all required outputs are confirmed.

## Retrieved Lessons
- **Sequential workflow**: Follow the order of calibrating fragments, building structures, resolving door positions, and finalizing with publication (sequential-floor-plan-construction).
- **Resource management**: Reuse starting stock (source_sheets, assembled_plan) and intermediate outputs (wall_solids, door_positions) to minimize calls (dependency-fp12-r20).
- **Sheet integration**: Use stitch_sheets to combine calibrated fragments into a unified plan (dependency-fp12-r19).

## Execution Checklist
1. **Calibrate east and west fragments**:  
   - Use `calibrate_east_sheet` and `calibrate_west_sheet` to produce `east_metric` and `west_metric`.  
   - Confirm `east_metric` and `west_metric` are in inventory.  

2. **Stitch fragments into assembled plan**:  
   - Use `stitch_sheets` to produce `assembled_plan`.  
   - Confirm `assembled_plan` is confirmed.  

3. **Build floor slabs and wall footprints**:  
   - Use `build_floor_slabs` to produce `floor_slabs`.  
   - Use `build_wall_footprints` to produce `wall_footprints`.  
   - Confirm `floor_slabs` and `wall_footprints` are confirmed.  

4. **Extrude walls to create solids**:  
   - Use `extrude_walls` to produce `wall_solids`.  
   - Confirm `wall_solids` is confirmed.  

5. **Resolve door positions**:  
   - Use `resolve_door_positions` to produce `door_positions`.  
   - Confirm `door_positions` is confirmed.  

6. **Cut openings in walls**:  
   - Use `cut_openings` to produce `walls_with_openings`.  
   - Confirm `walls_with_openings` is confirmed.  

7. **Publish complete model**:  
   - Use `publish` to export `complete_model` only when all required outputs (`floor_slabs`, `walls_with_openings`, `assembled_plan`, `door_positions`) are confirmed.  

## Cautions
- **Avoid repeating single-use operations**: Do not re-run tools like `calibrate_east_sheet` once completed.  
- **Verify inputs before proceeding**: Ensure all required outputs (e.g., `wall_solids`, `door_positions`) exist before applying subsequent steps.  
- **Follow dependency order**: `extrude_walls` must precede `resolve_door_positions` and `cut_openings` to ensure wall solids exist for door placement.  
- **Do not skip critical steps**: Missing `stitch_sheets` or `calibrate_mosaic` may prevent final publication, even if intermediate outputs are present.  

Current observations and environment feedback always override this skill.
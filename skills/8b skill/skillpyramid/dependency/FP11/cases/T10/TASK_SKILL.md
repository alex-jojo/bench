# Door Position Resolution Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve door positions in architectural plans using calibrated source sheets and wall data processing

## Possible Strategies
1. Calibrate east and west fragments to create a metric reference
2. Stitch fragments into an assembled plan
3. Extract and process wall axes across the plan
4. Resolve door positions using calibrated wall data
5. Verify all dependencies are met before final publication

## Retrieved Lessons
- **Calibration dependency**: Door positions require calibrated fragments (dependency-fp11-r19)
- **Sequential processing**: Wall data must be fully processed before door resolution (dependency-fp11-r14)
- **Network formation**: Wall endpoints must be welded and rooms traced before door positioning (dependency-fp11-r03)

## Execution Checklist
- [ ] Calibrate east fragment (`calibrate_east_sheet`)  
- [ ] Calibrate west fragment (`calibrate_west_sheet`)  
- [ ] Stitch calibrated sheets into assembled plan (`stitch_sheets`)  
- [ ] Extract wall axes across the plan (`extract_wall_axes`)  
- [ ] Split axes at intersections (`split_intersections`)  
- [ ] Weld coincident endpoints into network (`weld_endpoints`)  
- [ ] Trace enclosed rooms and boundaries (`trace_rooms`)  
- [ ] Resolve door positions using calibrated coordinates (`resolve_door_positions`)  
- [ ] Verify all required outputs are in inventory  
- [ ] Publish door_positions when all dependencies are satisfied (`publish`)

## Cautions
- Missing any calibration step will invalidate door position accuracy
- Wall data processing must be complete before door resolution
- Requires both east and west fragments for full metric calibration
- Final publication depends on having `walls_with_openings` and `floor_slabs` from starting stock

Current observations and environment feedback always override this skill.
# Assemble Complete Floor-Wall Model

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Orchestrate the systematic creation of architectural models with floors and walls featuring scheduled door openings by executing prerequisite steps in a defined order to ensure structural integrity and completeness.

## Possible Strategies
1. **Wall and Floor Foundation**  
   - Construct wall footprints (`build_wall_footprints`) and floor slabs (`build_floor_slabs`) from source sheets  
   - Extrude wall footprints to create full-height solids (`extrude_walls`)  

2. **Opening Integration**  
   - Trace room boundaries to define floor slab geometry (`trace_rooms`)  
   - Resolve door positions using wall networks and room boundaries (`resolve_door_positions`)  
   - Cut openings in wall solids based on resolved door positions (`cut_openings`)  

3. **Calibration and Assembly**  
   - Stitch drawing fragments into an assembled plan (`stitch_sheets`)  
   - Calibrate east and west fragments (`calibrate_east_sheet`, `calibrate_west_sheet`)  
   - Calibrate the assembled drawing (`calibrate_mosaic`)  

4. **Final Validation**  
   - Verify all required outputs (`walls_with_openings`, `floor_slabs`, `room_boundaries`) are available  
   - Publish the complete model only after full dependency resolution  

## Retrieved Lessons
- **Floor slabs must precede publication** (`build_floor_slabs` is required for `complete_model`)  
- **Walls with openings require extrusion and cutting** (`extrude_walls` → `cut_openings`)  
- **Door positions depend on wall networks and room boundaries** (`resolve_door_positions` requires both)  
- **Calibration is mandatory** if `assembled_plan` is not pre-calibrated  

## Execution Checklist
- **Confirm starting stock**: Ensure `source_sheets` is available  
- **Build wall footprints**: `build_wall_footprints` (produces `wall_footprints`)  
- **Extrude walls**: `extrude_walls` (produces `wall_solids`)  
- **Trace rooms**: `trace_rooms` (produces `room_boundaries`)  
- **Resolve door positions**: `resolve_door_positions` (produces `door_positions`)  
- **Cut openings**: `cut_openings` (produces `walls_with_openings`)  
- **Stitch sheets**: `stitch_sheets` (produces `assembled_plan`)  
- **Calibrate fragments**: `calibrate_east_sheet`, `calibrate_west_sheet`, `calibrate_mosaic`  
- **Verify outputs**: Confirm `walls_with_openings`, `floor_slabs`, `room_boundaries` are present  
- **Publish**: `publish` (requires all required outputs)  

## Cautions
- **Strict sequence**: Skipping prerequisites like `extrude_walls` will void the candidate  
- **Calibration dependency**: If `assembled_plan` is not pre-calibrated, execute calibration steps  
- **Resource limits**: Monitor work units (12 available) and remaining calls (14)  
- **Validation required**: Ensure all outputs are in inventory before submission  
- **Failure mode**: Missing `floor_slabs` or `walls_with_openings` will cause publication rejection  

Current observations and environment feedback always override this skill.
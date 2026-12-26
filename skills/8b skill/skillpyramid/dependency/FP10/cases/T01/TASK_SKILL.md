# Floor-Wall-Door Completion Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct a complete architectural model with floor slabs, extruded walls, and scheduled door openings using calibrated drawing fragments.

## Possible Strategies
1. **Assemble and Calibrate**: Use `stitch_sheets` to combine source_sheets into an assembled_plan, then calibrate with `calibrate_mosaic` to align fragments.
2. **Foundation First**: Build floor slabs (`build_floor_slabs`) and wall footprints (`build_wall_footprints`) before extruding walls.
3. **Door Integration**: Resolve door positions (`resolve_door_positions`) using room boundaries, then cut openings (`cut_openings`) in wall solids.
4. **Final Validation**: Confirm all required outputs (`floor_slabs`, `wall_solids`, `walls_with_openings`, `assembled_plan`) are present before publishing.

## Retrieved Lessons
- **Sequential Dependencies**: `build_floor_slabs` and `build_wall_footprints` must precede `extrude_walls` (dependency-fp10-r19).  
- **Door Position Criticality**: `resolve_door_positions` is required before `cut_openings` (dependency-fp10-r07).  
- **Assembled Plan Requirement**: `stitch_sheets` and `calibrate_mosaic` ensure alignment of source_sheets (dependency-fp10-r19).  
- **Publication Conditions**: `publish` requires all artifacts (`floor_slabs`, `walls_with_openings`, `assembled_plan`) to be confirmed (dependency-fp10-r20).  

## Execution Checklist
- **Step 1**: Use `stitch_sheets` to assemble source_sheets into `assembled_plan` (required for calibration).  
- **Step 2**: Calibrate the assembled plan with `calibrate_mosaic` to create `metric_mosaic`.  
- **Step 3**: Build floor slabs via `build_floor_slabs` to produce `floor_slabs`.  
- **Step 4**: Construct wall footprints using `build_wall_footprints` to generate `wall_footprints`.  
- **Step 5**: Extrude walls into solids with `extrude_walls` to create `wall_solids`.  
- **Step 6**: Resolve door positions with `resolve_door_positions` to determine `door_positions`.  
- **Step 7**: Cut openings in wall solids using `cut_openings` to form `walls_with_openings`.  
- **Step 8**: Verify inventory contains `floor_slabs`, `wall_solids`, `walls_with_openings`, and `assembled_plan`.  
- **Step 9**: Use `publish` to deliver the complete_model only when all required outputs are confirmed.  

## Cautions
- **No Skipping Steps**: Omitting `resolve_door_positions` or `stitch_sheets` invalidates the model (dependency-fp10-r07).  
- **Work Unit Limits**: Monitor remaining work units (initially 12) to avoid exceeding resource limits.  
- **Call Constraints**: Ensure remaining calls (initially 14) are sufficient for all operations.  
- **Inventory Validation**: Always inspect (`inspect`) the inventory before critical steps like `publish` to confirm all prerequisites.  
- **Avoid Redundancy**: Do not repeat completed operations (e.g., recalibrating already assembled sheets).  

Current observations and environment feedback always override this skill.
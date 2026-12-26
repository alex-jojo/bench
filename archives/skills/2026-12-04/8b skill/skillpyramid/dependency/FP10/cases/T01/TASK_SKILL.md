# Floor-Plan Complete Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model with room floors, full-height walls, and scheduled door openings by sequentially processing fragmented source sheets.

## Possible Strategies
1. **Stitch and Calibrate Fragments**: Use `stitch_sheets` to combine source_sheets into an `assembled_plan`, then calibrate fragments with `calibrate_east_sheet` and `calibrate_west_sheet` to create `metric_mosaic`.
2. **Construct Structural Bases**: Build floor slabs (`build_floor_slabs`) and wall footprints (`build_wall_footprints`) as prerequisites for wall extrusion.
3. **Extrude and Modify Walls**: Generate wall solids via `extrude_walls`, resolve door positions with `resolve_door_positions`, then cut openings using `cut_openings` to produce `walls_with_openings`.
4. **Validate Inventory**: Confirm all required outputs (`floor_slabs`, `wall_solids`, `walls_with_openings`, `assembled_plan`) are present before finalizing.

## Retrieved Lessons
- **Floor Slabs as Precondition** (`dependency-fp10-r04`): `build_floor_slabs` must precede `publish` to ensure room floors are included.
- **Door Position Resolution** (`dependency-fp10-r17`): `resolve_door_positions` must execute before `cut_openings` to locate openings accurately.
- **Wall Extrusion Criticality** (`dependency-fp10-r09`): `extrude_walls` is required to generate `wall_solids`, which are mandatory for `walls_with_openings`.
- **Sequential Workflow** (`floor-plan-construction-workflow`): Wall network formation, room boundaries, and structural bases must precede openings.

## Execution Checklist
- **Step 1**: `stitch_sheets` → Confirm `assembled_plan` is in inventory.  
- **Step 2**: `calibrate_east_sheet` and `calibrate_west_sheet` → Generate `east_metric` and `west_metric`.  
- **Step 3**: `build_floor_slabs` → Produce `floor_slabs` for room floors.  
- **Step 4**: `build_wall_footprints` → Create `wall_footprints` for extrusion.  
- **Step 5**: `extrude_walls` → Generate `wall_solids` from footprints.  
- **Step 6**: `resolve_door_positions` → Derive `door_positions` for openings.  
- **Step 7**: `cut_openings` → Create `walls_with_openings` with door openings.  
- **Step 8**: `inspect` → Verify inventory contains `floor_slabs`, `wall_solids`, `walls_with_openings`, and `assembled_plan`.  
- **Step 9**: `publish` → Submit `complete_model` only if all required outputs are confirmed.

## Cautions
- **Missing Floor Slabs**: Omitting `build_floor_slabs` will void the model (as seen in `dependency-fp10-r04`).  
- **Incorrect Order**: Executing `cut_openings` before `resolve_door_positions` or `extrude_walls` will fail (per `dependency-fp10-r17` and `dependency-fp10-r09`).  
- **Calibration Dependency**: If `assembled_plan` is missing, `stitch_sheets` must run first.  
- **Resource Limits**: Monitor remaining calls and work units; this workflow consumes 14 calls and 12 work units.  
- **Inventory Validation**: Always use `inspect` before `publish` to confirm all required outputs are present.  

Current observations and environment feedback always override this skill.
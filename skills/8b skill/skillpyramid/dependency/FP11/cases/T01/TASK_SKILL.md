# Complete Floor-Plan Model Construction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct a complete floor-plan model with room floors, walls, and scheduled door openings using sequential processing and calibrated drawings.

## Possible Strategies
1. Calibrate east and west fragments to align drawing fragments.
2. Stitch sheets to create an assembled plan.
3. Build wall footprints and extrude to full height.
4. Resolve door positions and cut openings in wall solids.
5. Construct floor slabs.
6. Verify all required outputs are available before submission.

## Retrieved Lessons
- **Floor Slabs Foundation**: `build_floor_slabs` must precede `publish` to generate `floor_slabs` (dependency-fp11-r02).
- **Wall Extrusion and Openings**: `extrude_walls` and `cut_openings` are critical for `walls_with_openings` (dependency-fp11-r09).
- **Sequential Processing**: Walls must be built and extruded before resolving door positions (dependency-fp11-r10).
- **Calibration Requirement**: East and west fragments must be calibrated before stitching (dependency-fp11-r18).

## Execution Checklist
- **Step 1**: Calibrate east fragment using `calibrate_east_sheet` (produces `east_metric`).  
  *Check*: `east_metric` in inventory.
- **Step 2**: Calibrate west fragment using `calibrate_west_sheet` (produces `west_metric`).  
  *Check*: `west_metric` in inventory.
- **Step 3**: Stitch sheets using `stitch_sheets` (produces `assembled_plan`).  
  *Check*: `assembled_plan` in inventory.
- **Step 4**: Build wall footprints using `build_wall_footprints` (produces `wall_footprints`).  
  *Check*: `wall_footprints` in inventory.
- **Step 5**: Extrude walls using `extrude_walls` (produces `wall_solids`).  
  *Check*: `wall_solids` in inventory.
- **Step 6**: Resolve door positions using `resolve_door_positions` (produces `door_positions`).  
  *Check*: `door_positions` in inventory.
- **Step 7**: Cut openings using `cut_openings` (produces `walls_with_openings`).  
  *Check*: `walls_with_openings` in inventory.
- **Step 8**: Build floor slabs using `build_floor_slabs` (produces `floor_slabs`).  
  *Check*: `floor_slabs` in inventory.
- **Step 9**: Inspect inventory using `inspect` to confirm all required outputs (`floor_slabs`, `walls_with_openings`, `assembled_plan`) are present.
- **Step 10**: Submit model using `publish` when all artifacts are confirmed.

## Cautions
- **Work Unit Limit**: 12 work units available; avoid redundant operations.
- **Order Dependency**: `cut_openings` requires `wall_solids` and `door_positions` to be present.
- **Calibration Necessity**: Missing calibration steps (east/west) will invalidate `assembled_plan`.
- **Submission Condition**: `publish` only succeeds if all required outputs are confirmed in inventory.

Current observations and environment feedback always override this skill.
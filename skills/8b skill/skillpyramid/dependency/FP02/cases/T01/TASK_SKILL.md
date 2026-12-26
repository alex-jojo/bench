# Complete Floor-Plan Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model with calibrated walls, floor slabs, and door openings using standardized processing sequences.

## Possible Strategies
1. Construct foundational floor slabs and wall footprints
2. Extrude walls to create structural solids
3. Resolve door positions using geometric references
4. Cut openings in wall solids with precise coordinates
5. Assemble and calibrate drawing fragments for metric alignment
6. Verify all required outputs before final publication

## Retrieved Lessons
- **Floor Slabs Prerequisite**: `build_floor_slabs` must precede `publish` (dependency-fp02-r08)
- **Door Position Dependency**: `resolve_door_positions` is mandatory before `cut_openings` (dependency-fp02-r07)
- **Standardized Wall Sequence**: `build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings` (wall-openings-preparation)
- **Calibration Requirement**: `stitch_sheets` and `calibrate_mosaic` are needed for metric alignment (dependency-fp02-r12)

## Execution Checklist
1. **Confirm Starting Inventory**: 
   - Verify `source_sheets` is available from starting_stock
   - Check for existing `assembled_plan` or `metric_mosaic` (optional)

2. **Build Floor Slabs**:
   - Use `build_floor_slabs` to create `floor_slabs`
   - Confirm output appears in `available_outputs`

3. **Construct Wall Footprints**:
   - Execute `build_wall_footprints` to generate `wall_footprints`
   - Validate output presence before proceeding

4. **Extrude Wall Structures**:
   - Run `extrude_walls` to produce `wall_solids`
   - Ensure output is available for subsequent steps

5. **Resolve Door Positions**:
   - Use `resolve_door_positions` to generate `door_positions`
   - Confirm coordinates are valid for opening placement

6. **Cut Scheduled Openings**:
   - Execute `cut_openings` with `wall_solids` and `door_positions`
   - Verify `walls_with_openings` appears in inventory

7. **Assemble Drawing Fragments**:
   - Run `stitch_sheets` to create `assembled_plan`
   - Confirm successful registration of fragments

8. **Calibrate Assembled Plan**:
   - Use `calibrate_mosaic` to produce `metric_mosaic`
   - Validate metric alignment for final publication

9. **Final Verification**:
   - Check `floor_slabs`, `walls_with_openings`, and `metric_mosaic` are present
   - Ensure all required outputs match `complete_model` criteria

10. **Publish Deliverable**:
    - Use `publish` only when all artifacts are confirmed
    - Finalize work order with successful publication

## Cautions
- Work units are limited (12 available); prioritize critical steps
- Avoid repeating completed operations (e.g., don't re-extrude walls)
- Calibration requires assembled drawing fragments (`assembled_plan`)
- If any step fails, inspect missing outputs before retrying
- Starting_stock may contain pre-existing artifacts that can be reused

Current observations and environment feedback always override this skill.
# Complete Floor-Plan Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model with structural elements (floors, walls) and scheduled door openings from source drawings, following validated processing sequences.

## Possible Strategies
1. **Sequential Construction**: 
   - Build floor slabs and wall footprints from source sheets
   - Extrude walls into full-height solids
   - Resolve door positions in model coordinates
   - Cut openings in wall solids
   - Calibrate fragments and assemble the plan

2. **Dependency Management**:
   - Ensure wall solids are created before door operations
   - Verify calibration steps for fragment alignment
   - Confirm all required outputs are present before submission

## Retrieved Lessons
- **Wall-First Principle**: Walls must be extruded into solids before door openings can be cut (dependency-fp11-r10)
- **Floor Slab Requirement**: Floor slabs are a mandatory component for complete_model (dependency-fp11-r02)
- **Positional Accuracy**: Door positions require wall solids as input (dependency-fp11-r19)
- **Calibration Necessity**: Assembled plan requires calibrated fragments (dependency-fp11-r14)

## Execution Checklist
1. **Verify Starting Stock**:
   - Confirm source_sheets are available
   - Check for existing floor_slabs (if applicable)

2. **Construct Base Elements**:
   - Use `build_floor_slabs` to create floor slabs
   - Execute `build_wall_footprints` for wall foundations

3. **Develop Wall Structures**:
   - Run `extrude_walls` to generate wall_solids
   - Validate wall_solids existence before proceeding

4. **Handle Door Openings**:
   - Execute `resolve_door_positions` for opening coordinates
   - Apply `cut_openings` to create walls_with_openings

5. **Calibrate and Assemble**:
   - Use `stitch_sheets` to register fragments
   - Calibrate east/west sheets with `calibrate_east_sheet`/`calibrate_west_sheet`
   - Combine into `assembled_plan` via `stitch_sheets`

6. **Final Validation**:
   - Confirm all required outputs (floor_slabs, wall_solids, doors_with_openings, assembled_plan) are present
   - Check work unit availability for submission

7. **Submission**:
   - Use `publish` only when all artifacts are confirmed in inventory

## Cautions
- **Missing Calibration**: Without east/west calibration, assembled_plan will be misaligned
- **Order Dependency**: Wall solids must precede door operations; otherwise, `cut_openings` fails
- **Floor Slab Requirement**: Absence of floor_slabs will prevent complete_model submission
- **Work Unit Management**: Reserve work units for final submission; avoid unnecessary operations
- **Fragment Alignment**: Ensure stitched sheets are properly calibrated before final assembly

Current observations and environment feedback always override this skill.
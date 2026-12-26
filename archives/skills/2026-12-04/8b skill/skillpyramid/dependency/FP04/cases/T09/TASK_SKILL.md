# Complete Floor-Plan Model Construction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct a complete floor-plan model with room floors, walls, and all scheduled door openings using sequential processing and inventory validation.

## Possible Strategies
1. **Sequential Processing**: 
   - Build floor slabs and wall footprints first to establish foundational geometry.
   - Extrude walls into full-height solids to enable door opening scheduling.
   - Resolve door positions using wall solids to generate accurate openings.
   - Cut openings in wall solids with resolved positions to finalize wall structures.
   - Assemble the final model using available outputs and publish.

2. **Dependency Management**:
   - Ensure `wall_solids` is available before resolving door positions or cutting openings.
   - Validate all required outputs (`floor_slabs`, `walls_with_openings`, `assembled_plan`) before submission.

## Retrieved Lessons
- **dependency-fp04-r16**: A valid path includes `build_floor_slabs` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish`. All intermediate outputs must be retained.
- **dependency-fp04-r17**: `cut_openings` requires `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`). Missing these voids the candidate.
- **dependency-fp04-r08**: `resolve_door_positions` depends on `wall_solids`, and `cut_openings` depends on both `wall_solids` and `door_positions`. Skipping these steps causes publication failure.

## Execution Checklist
1. **Build Floor Slabs**:
   - Input: `assembled_plan` (from starting stock)
   - Action: `build_floor_slabs`
   - Check: Confirm `floor_slabs` is in `available_outputs`

2. **Build Wall Footprints**:
   - Input: `assembled_plan` (from starting stock)
   - Action: `build_wall_footprints`
   - Check: Confirm `wall_footprints` is in `available_outputs`

3. **Extrude Walls**:
   - Input: `wall_footprints` (from previous step)
   - Action: `extrude_walls`
   - Check: Confirm `wall_solids` is in `available_outputs`

4. **Resolve Door Positions**:
   - Input: `wall_solids` (from previous step)
   - Action: `resolve_door_positions`
   - Check: Confirm `door_positions` is in `available_outputs`

5. **Cut Openings**:
   - Inputs: `wall_solids` (from step 3), `door_positions` (from step 4)
   - Action: `cut_openings`
   - Check: Confirm `walls_with_openings` is in `available_outputs`

6. **Publish Final Model**:
   - Inputs: `floor_slabs` (step 1), `walls_with_openings` (step 5), `assembled_plan` (starting stock)
   - Action: `publish`
   - Check: All required outputs are present in `available_outputs` before submission

## Cautions
- **Critical Dependencies**: 
  - `cut_openings` and `resolve_door_positions` require `wall_solids` to be available. Missing these voids the candidate.
  - `build_floor_slabs` must precede `extrude_walls` to ensure floor structures are ready for wall integration.
- **Inventory Validation**: 
  - Always inspect `available_outputs` before proceeding to avoid missing prerequisites.
  - Publication fails if `walls_with_openings` or `floor_slabs` are missing.
- **Order Sensitivity**: 
  - Reordering steps (e.g., resolving doors before extruding walls) causes failures. Stick to validated sequences.
- **Resource Limits**: 
  - Monitor remaining calls and work units to avoid exceeding limits during processing.
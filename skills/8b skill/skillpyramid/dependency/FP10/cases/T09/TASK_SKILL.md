# Floor-Plan Complete Model Construction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct a complete floor plan model with room floors, full-height walls, and scheduled door openings by following critical operational dependencies.

## Possible Strategies
1. Build foundational floor slabs and wall footprints
2. Extrude walls into solids and resolve door positions
3. Cut openings in walls using resolved door positions
4. Validate all required outputs before final submission

## Retrieved Lessons
- **floor-plan-construction-workflow**: Modular operation sequencing with strict dependency order
- **dependency-fp10-r04**: Floor slabs are mandatory prerequisite for complete_model
- **dependency-fp10-r17**: Door position resolution must precede opening creation
- **dependency-fp10-r09**: Wall extrusion is critical for complete_model
- **dependency-fp10-r20**: Verified sequence of operations for successful publication

## Execution Checklist
1. **Build Floor Slabs**  
   - Use `build_floor_slabs` to generate `floor_slabs` from source sheets  
   - Verify `floor_slabs` appears in inventory via `inspect`

2. **Construct Wall Footprints & Extrude Walls**  
   - Execute `build_wall_footprints` to create `wall_footprints`  
   - Run `extrude_walls` to produce `wall_solids`  
   - Confirm `wall_solids` exists through `inspect`

3. **Resolve Door Positions**  
   - Apply `resolve_door_positions` to generate `door_positions`  
   - Validate `door_positions` in inventory with `inspect`

4. **Cut Openings in Walls**  
   - Execute `cut_openings` using `door_positions` to create `walls_with_openings`  
   - Verify `walls_with_openings` appears via `inspect`

5. **Final Validation & Submission**  
   - Confirm inventory contains: `floor_slabs`, `wall_solids`, `walls_with_openings`, `room_boundaries`  
   - Execute `publish` to deliver `complete_model` when all required outputs are confirmed

## Cautions
- **Order Sensitivity**: Strict sequence is required (floor slabs → walls → door positions → openings)  
- **Inventory Verification**: Always use `inspect` after major operations to confirm outputs  
- **No Repeats**: Avoid reusing completed processing operations  
- **Critical Dependencies**: Missing any required output (e.g., `floor_slabs`) will invalidate the model  
- **Submission Condition**: Only use `publish` when all artifacts are confirmed in inventory  

Current observations and environment feedback always override this skill.
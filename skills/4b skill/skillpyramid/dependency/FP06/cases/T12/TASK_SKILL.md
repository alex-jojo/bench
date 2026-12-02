# Complete Model Construction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Integrate room floors and walls with scheduled door openings into a cohesive architectural model, ensuring all required artifacts are validated before publication.

## Possible Strategies
1. **Validate Existing Outputs**: Confirm pre-existing artifacts like `assembled_plan`, `door_positions`, and `room_boundaries` are in the inventory.  
2. **Process Walls with Openings**: Use `cut_openings` to modify wall solids with door placements, producing `walls_with_openings`.  
3. **Build Structural Components**: Execute `build_floor_slabs` to generate floor slabs based on room boundaries.  
4. **Final Assembly**: Use `publish` only after all required outputs (`floor_slabs`, `walls_with_openings`, `room_boundaries`) are confirmed in the inventory.  

## Retrieved Lessons
- **complete-model-construction**: Workflow structure for sequential integration of structural, spatial, and calibration steps.  
- **dependency-fp06-r03**: `build_floor_slabs` is critical to fulfill the target deliverable (`complete_model`).  
- **dependency-fp06-r09**: `cut_openings` is required to generate `walls_with_openings` for door integration.  
- **dependency-fp06-r16**: Validate `wall_solids` and `room_boundaries` before finalizing the model.  

## Execution Checklist
- **Confirm Inventory**: Ensure `assembled_plan`, `door_positions`, and `room_boundaries` are present.  
- **Execute `cut_openings`**: Modify wall solids to include door openings, producing `walls_with_openings`.  
- **Execute `build_floor_slabs`**: Generate floor slabs based on room boundaries.  
- **Publish**: Use `publish` only when all required artifacts (`floor_slabs`, `walls_with_openings`, `room_boundaries`) are confirmed in the inventory.  

## Cautions
- **Avoid Repeating Operations**: Do not re-run `build_floor_slabs` or `cut_openings` if their outputs are already confirmed.  
- **Verify Calibration**: If fragments are misaligned, use `calibrate_mosaic` or `stitch_sheets` to align them.  
- **Check Resource Limits**: Ensure work units and calls are sufficient for all steps.  
- **Final Validation**: `publish` succeeds only when every artifact in the target deliverable (`complete_model`) is validated.  

Current observations and environment feedback always override this skill.
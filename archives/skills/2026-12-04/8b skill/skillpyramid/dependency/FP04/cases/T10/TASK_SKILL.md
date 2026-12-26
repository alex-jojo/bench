# Deliver Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate door positions in model coordinates by sequentially processing wall geometry and openings, ensuring all prerequisites are met before final submission.

## Possible Strategies
1. **Coordinate System Alignment**: Use `stitch_sheets` to assemble drawing fragments into a common frame (if needed)  
2. **Wall Network Formation**: Execute `weld_endpoints` to join wall endpoints before extrusion  
3. **Wall Extrusion**: Build wall footprints (`build_wall_footprints`) then extrude to create wall solids  
4. **Door Position Resolution**: Use `resolve_door_positions` with wall solids to determine openings  
5. **Final Submission**: Verify all required outputs are present before publishing  

## Retrieved Lessons
- **Dependency Chain**: `resolve_door_positions` requires `wall_solids` (from `extrude_walls`), which depends on `wall_footprints` (from `build_wall_footprints`)  
- **Sequential Processing**: `weld_endpoints` must precede wall extrusion to form coherent wall networks  
- **Inventory Validation**: Missing intermediate outputs like `wall_solids` will block door position resolution  

## Execution Checklist
1. **Confirm Wall Network**:  
   - Check if `wall_network` exists (from `weld_endpoints`)  
   - If missing, execute `weld_endpoints`  

2. **Build Wall Footprints**:  
   - Use `build_wall_footprints` to generate `wall_footprints`  
   - Verify output is in available_outputs  

3. **Extrude Walls**:  
   - Execute `extrude_walls` to produce `wall_solids`  
   - Confirm `wall_solids` appears in inventory  

4. **Resolve Door Positions**:  
   - Call `resolve_door_positions` with `wall_solids` as input  
   - Ensure `door_positions` is generated  

5. **Final Verification**:  
   - Check `door_positions` is in available_outputs  
   - Use `publish` to submit deliverable  

## Cautions
- **Missing Prerequisites**: Skipping `weld_endpoints` or `build_wall_footprints` will prevent wall extrusion  
- **Irreversible Steps**: Repeating completed operations (e.g., re-extruding walls) voids the candidate  
- **Inventory Dependencies**: `resolve_door_positions` fails without `wall_solids` or `door_positions`  
- **Order Sensitivity**: Must extrude walls before resolving door positions  

Current observations and environment feedback always override this skill.
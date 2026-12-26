# Cut Openings Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Modify wall structures by cutting scheduled openings using resolved door positions and existing wall data.

## Possible Strategies
1. Ensure prerequisite wall network and solids are available
2. Resolve door positions using split axes
3. Cut openings in wall solids based on door positions
4. Verify final output before submission

## Retrieved Lessons
- **Wall Openings Workflow (dependency-fp02-r06)**: Requires extrusion of walls into solids before cutting openings
- **Door Position Resolution (dependency-fp02-r01)**: Depends on split axes and welded wall network for accurate positioning
- **Sequential Processing (dependency-fp02-r12)**: Confirms wall solids must exist before openings can be cut

## Execution Checklist
1. **Inspect Inventory**: 
   - Check if `wall_network` exists (from split_axes and weld_endpoints)
   - Verify `wall_solids` are available (from extrude_walls)
   - Confirm `split_axes` and `assembled_plan` are present

2. **Resolve Door Positions**:
   - If `door_positions` missing, execute `resolve_door_positions` using `wall_network`

3. **Cut Openings**:
   - If `walls_with_openings` not present, run `cut_openings` with `wall_solids` and `door_positions`

4. **Final Verification**:
   - Confirm `walls_with_openings` is in available_outputs
   - Ensure all required outputs (walls_with_openings) are complete

## Cautions
- Missing `wall_network` or `wall_solids` will void the workflow
- Cannot repeat completed processing steps
- Requires strict sequence: weld_endpoints → extrude_walls → resolve_door_positions → cut_openings
- Work units are limited (12 available), prioritize essential steps

Current observations and environment feedback always override this skill.
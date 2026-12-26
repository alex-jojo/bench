# Deliver Walls with Scheduled Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver walls with all scheduled openings cut by sequentially extruding walls, resolving door positions, and executing opening cuts.

## Possible Strategies
1. Extrude walls to create solids using existing wall axes and split axes
2. Resolve door positions from the assembled plan data
3. Cut openings in wall solids using resolved door positions
4. Validate all required outputs before final publication

## Retrieved Lessons
- **dependency-fp03-r13**: Wall openings require sequential wall construction and door positioning
- **complete-architectural-model-assembly**: Integrate door position resolution with wall openings
- **dependency-fp03-r19**: Ensure wall network completion before openings

## Execution Checklist
1. **Verify wall_solids existence**: 
   - If not present, execute `extrude_walls` (cost: 1 work unit)
   - Confirm output `wall_solids` in available_outputs

2. **Resolve door positions**: 
   - Execute `resolve_door_positions` (cost: 1 work unit)
   - Confirm output `door_positions` in available_outputs

3. **Cut openings**: 
   - Execute `cut_openings` (cost: 1 work unit)
   - Confirm output `walls_with_openings` in available_outputs

4. **Final validation**: 
   - Use `inspect` to verify all required outputs are present
   - Ensure remaining work units ≥ 0 and calls ≥ 1

5. **Submission**: 
   - Execute `publish` only when all artifacts are confirmed
   - Ends the work order upon successful delivery

## Cautions
- Cannot repeat completed processing (e.g., extrude_walls after wall_solids exists)
- Requires valid wall_solids and door_positions inputs
- Must conserve work units for critical operations (3 units required for core steps)
- If any step fails, restart from the last confirmed inventory state
- Starting_stock includes necessary fragments (assembled_plan, split_axes, wall_axes) but may require additional processing
Current observations and environment feedback always override this skill.
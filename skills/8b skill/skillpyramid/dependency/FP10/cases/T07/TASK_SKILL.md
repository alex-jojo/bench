# Wall Openings Processing Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver walls with all scheduled openings cut by sequentially extruding walls, resolving door positions, and cutting openings.

## Possible Strategies
1. Verify prerequisite outputs (`wall_solids`, `door_positions`) are available
2. Execute missing operations in this order: 
   - Build wall footprints → Extrude walls → Resolve door positions → Cut openings
3. Validate final output (`walls_with_openings`) before submission

## Retrieved Lessons
- **floor-plan-construction-workflow**: Modular operation sequencing ensures structural integrity
- **dependency-fp10-r17**: Door position resolution must precede opening cuts
- **dependency-fp10-r12**: Wall extrusion and opening cuts require sequential processing

## Execution Checklist
- Check if `wall_solids` is in confirmed inventory:
  - If missing: Execute `build_wall_footprints` → `extrude_walls`
- Check if `door_positions` is in confirmed inventory:
  - If missing: Execute `resolve_door_positions`
- Execute `cut_openings` using available `wall_solids` and `door_positions`
- Verify `walls_with_openings` is in confirmed inventory
- Execute `publish` when all required outputs are available

## Cautions
- Missing `wall_solids` or `door_positions` will void the workflow
- Cannot repeat completed operations or use missing inputs
- Starting_stock includes `assembled_plan` but requires explicit wall operations
- Work units are limited (12 available), prioritize essential operations

Current observations and environment feedback always override this skill.
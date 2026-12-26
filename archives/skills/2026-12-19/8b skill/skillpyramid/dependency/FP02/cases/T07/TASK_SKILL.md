# Create Walls with Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `walls_with_openings` by resolving door positions and cutting openings into wall solids, using available plan fragments and structural data.

## Possible Strategies
1. **Resolve Door Positions**: Use `resolve_door_positions` to determine opening locations from the `assembled_plan` and `source_sheets`.
2. **Cut Openings**: Apply `cut_openings` to `wall_solids` (derived from `assembled_plan`) using resolved door positions.
3. **Verify Dependencies**: Ensure `assembled_plan` and `source_sheets` are present to avoid recalculating foundational data.

## Retrieved Lessons
- **Standardized Workflow**: Follow the sequence `resolve_door_positions` → `cut_openings` to ensure openings align with structural data (from `create-walls-with-openings`).
- **Axis Splitting Dependency**: While `split_intersections` and `weld_endpoints` are typically required for wall networks, `assembled_plan` may already provide sufficient structural context to bypass these steps (from `dependency-fp02-r10`).
- **Critical Failure Mode**: Missing `door_positions` or `wall_solids` will invalidate `walls_with_openings` (from `dependency-fp02-r03`).

## Execution Checklist
- **Confirm Inputs**: Ensure `assembled_plan` and `source_sheets` are in the inventory.  
- **Resolve Door Positions**: Execute `resolve_door_positions` to generate `door_positions`.  
- **Cut Openings**: Run `cut_openings` using `wall_solids` (derived from `assembled_plan`) and `door_positions`.  
- **Verify Output**: Confirm `walls_with_openings` is produced before using `publish`.

## Cautions
- **Do Not Skip Axis Splitting**: If `assembled_plan` lacks structural detail, `split_intersections` and `weld_endpoints` may be required (from `dependency-fp02-r10`).  
- **Avoid Redundant Steps**: Skip `build_wall_footprints` and `extrude_walls` if `assembled_plan` already contains `wall_solids`.  
- **Resource Limits**: Monitor work units (12 available) and calls (14 remaining) to avoid exceeding limits during sequential operations.  

Current observations and environment feedback always override this skill.
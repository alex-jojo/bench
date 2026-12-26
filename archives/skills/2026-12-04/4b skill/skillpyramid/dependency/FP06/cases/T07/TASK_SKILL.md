# Cut Walls with Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls_with_openings by first creating wall_solids from assembled_plan and then cutting scheduled openings, ensuring all required outputs are in the confirmed inventory.

## Possible Strategies
1. **Generate Wall Solids**: Use `extrude_walls` to create wall_solids from assembled_plan.
2. **Cut Openings**: Apply `cut_openings` to modify wall_solids with scheduled openings, producing walls_with_openings.

## Retrieved Lessons
- **complete-model-construction**: Sequential structural processes (extrude_walls → cut_openings) are critical for model completeness.
- **dependency-fp06-r16**: Required outputs (wall_solids, walls_with_openings) must be confirmed in the inventory before publishing.

## Execution Checklist
1. **Check Inventory**: Confirm assembled_plan and source_sheets are available.
2. **Generate Wall Solids**: 
   - Execute `extrude_walls` using assembled_plan as input to produce wall_solids.
3. **Resolve Door Positions**: 
   - Run `resolve_door_positions` to map scheduled openings to model coordinates.
4. **Cut Openings**: 
   - Apply `cut_openings` to wall_solids to create walls_with_openings.
5. **Verify Outputs**: Ensure walls_with_openings is in the confirmed inventory.
6. **Publish**: Use `publish` only when all required artifacts (walls_with_openings) are validated.

## Cautions
- **Resource Management**: Monitor work_units to avoid exceeding limits during extrude_walls and cut_openings.
- **Order Dependency**: Ensure wall_solids are generated before cutting openings; reverse order voids the candidate.
- **Inventory Check**: Always verify inputs (e.g., wall_solids) exist before proceeding to avoid invalid actions.
- **Single-Use Processing**: Do not repeat completed steps (e.g., extrude_walls) or use missing inputs (e.g., wall_axes).

Current observations and environment feedback always override this skill.
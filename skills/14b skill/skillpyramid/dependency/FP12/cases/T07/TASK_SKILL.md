# Wall Model with Openings Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Structural Model Assembly: Deliver walls_with_openings by processing an assembled_plan with scheduled openings

## Possible Strategies
1. Derive wall footprints from assembled_plan
2. Extrude footprints into full-height walls
3. Resolve door/window positions in model coordinates
4. Cut openings into wall solids
5. Verify deliverable completeness for submission

## Retrieved Lessons
- **complete-model-assembly-workflow**: Confirmed that wall_network must be available before extruding walls
- **dependency-fp12-r18**: Validated sequence: build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings
- **dependency-fp12-r13**: Requires door position resolution before cutting operations

## Execution Checklist
1. **Confirm wall footprints**: Use `build_wall_footprints` to generate wall foundations from assembled_plan
2. **Generate wall solids**: Execute `extrude_walls` to create full-height wall_solids
3. **Map openings**: Run `resolve_door_positions` to locate scheduled openings in model coordinates
4. **Cut openings**: Use `cut_openings` with wall_solids and door_positions to produce walls_with_openings
5. **Verify deliverable**: Only call `publish` when walls_with_openings is confirmed in inventory

## Cautions
- Avoid redundant processing of already-generated wall footprints
- Verify door position resolution precedes cutting operations
- Ensure work units remain sufficient for all required steps (12 available)
- Do not assume wall_network is precomputed - build_wall_footprints must be executed explicitly
- Confirm walls_with_openings is in inventory before final submission

Current observations and environment feedback always override this skill.
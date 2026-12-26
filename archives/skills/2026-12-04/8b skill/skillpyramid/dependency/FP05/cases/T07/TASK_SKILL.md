# Create Walls with Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls with all scheduled openings cut by sequentially building wall footprints, extruding walls, resolving door positions, and cutting openings.

## Possible Strategies
1. Verify wall footprints are available or build them from source sheets
2. Extrude wall footprints into full-height wall solids
3. Locate door positions for openings
4. Cut openings in wall solids to produce final output

## Retrieved Lessons
- **Extrude walls before cutting openings** (dependency-fp05-r04): Requires `extrude_walls` to create wall solids before `cut_openings`
- **Wall extrusion is required for complete model** (dependency-fp05-r19): Confirms `extrude_walls` is mandatory for structural completeness
- **Structured workflow for model composition** (sequential-model-assembly-schema): Provides phase-based processing framework

## Execution Checklist
1. **Check wall footprints availability**:
   - If `wall_footprints` not in inventory, execute `build_wall_footprints` from source sheets
2. **Extrude walls**:
   - Execute `extrude_walls` to create `wall_solids` from existing `wall_footprints`
3. **Resolve door positions**:
   - Execute `resolve_door_positions` to determine opening locations
4. **Cut openings**:
   - Execute `cut_openings` using `wall_solids` and `door_positions` to produce `walls_with_openings`
5. **Verify completion**:
   - Confirm `walls_with_openings` is in inventory
   - Use `inspect` to verify all required outputs are present
   - Execute `publish` to submit deliverable

## Cautions
- Ensure all prerequisite outputs are available before each step
- Avoid repeating completed processing operations
- If `wall_footprints` are missing, prioritize building them before extrusion
- Verify `door_positions` is generated before attempting to cut openings
- Do not skip steps in the sequence as dependencies are critical for successful output

Current observations and environment feedback always override this skill.
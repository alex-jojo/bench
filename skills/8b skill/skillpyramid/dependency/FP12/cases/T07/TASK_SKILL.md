# Prepare Walls with Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Prepare walls with all scheduled openings cut by sequentially generating wall solids, resolving door positions, and cutting openings.

## Possible Strategies
1. Generate full-height wall solids from footprints
2. Resolve door positions using model coordinates
3. Cut openings in wall solids based on door positions

## Retrieved Lessons
- **Cut openings after door position resolution** (dependency-fp12-r02): `cut_openings` requires `door_positions` and `wall_solids`
- **Sequential wall preparation** (dependency-fp12-r13): `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`
- **Resource management** (dependency-fp12-r04): Ensure all required outputs are available before submission

## Execution Checklist
1. **Check for wall_solids**: 
   - If missing, execute `extrude_walls` from `wall_footprints` (ensure `build_wall_footprints` has run)
2. **Resolve door positions**:
   - Execute `resolve_door_positions` to generate `door_positions` for opening placement
3. **Cut openings**:
   - Execute `cut_openings` using `wall_solids` and `door_positions` to produce `walls_with_openings`
4. **Verify inventory**:
   - Use `inspect` to confirm `walls_with_openings` is in the confirmed inventory
5. **Submit deliverable**:
   - Execute `publish` when all required artifacts are present

## Cautions
- Ensure `wall_solids` are available before attempting `cut_openings`
- Monitor work units (12 available) - each processing step costs 1 work unit
- Verify all required outputs are in inventory before submission
- If `walls_with_openings` is missing, recheck door position resolution and wall extrusion steps

Current observations and environment feedback always override this skill.
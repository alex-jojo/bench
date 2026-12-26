# Wall Model with Openings Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
MODEL_CONSTRUCTION: Deliver walls_with_openings by cutting scheduled openings in wall solids derived from existing plan data

## Possible Strategies
1. Use wall_network from starting_stock to generate wall_solids via extrude_walls
2. Derive room_boundaries via trace_rooms if not precomputed
3. Locate door positions using resolve_door_positions with wall_network and room_boundaries
4. Cut openings into wall_solids using cut_openings
5. Verify deliverable completeness before publishing

## Retrieved Lessons
- dependency-fp12-r18: Confirmed sequence for wall model assembly with openings (extrude_walls → resolve_door_positions → cut_openings)
- complete-model-assembly-workflow: Shows synchronization of floor/wall elements with room boundaries
- dependency-fp12-r13: Demonstrates handling of scheduled openings in wall models using wall_network

## Execution Checklist
1. **Check for room_boundaries**: If not in inventory, execute `trace_rooms` to derive room boundaries
2. **Generate wall_solids**: Use `extrude_walls` on wall_network (from starting_stock) to produce wall_solids
3. **Resolve door positions**: Execute `resolve_door_positions` using wall_network and room_boundaries to produce door_positions
4. **Cut wall openings**: Run `cut_openings` with wall_solids and door_positions to generate walls_with_openings
5. **Final verification**: Use `inspect` to confirm walls_with_openings is in inventory, then call `publish`

## Cautions
- Must ensure wall_solids are generated before cut operations (extrude_walls must precede cut_openings)
- Door position resolution depends on accurate wall_network and room_boundaries data
- Cannot reuse completed operations from starting_stock (e.g., if wall_solids is missing, extrude_walls must be executed)
- If resolve_door_positions fails, check for missing room_boundaries or invalid wall_network data
- Always confirm all required outputs are present in inventory before publishing

Current observations and environment feedback always override this skill.
# Complete Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Model assembly for architectural deliverables requiring synchronized generation of floor slabs, walls with openings, and door position data.

## Possible Strategies
Coordinate sequential processing of interdependent components following:
1. Extrude wall footprints to create solids
2. Construct floor slabs from room boundaries
3. Cut scheduled openings using resolved door positions
4. Verify all deliverables before final publication

## Retrieved Lessons
- Inventory verification is critical for interdependent components (model-assembly-coordination)
- Floor slabs must be built after room boundaries are defined (dependency-fp07-r16)
- Wall solids must be generated before cutting openings (dependency-fp07-r10)

## Execution Checklist
1. Confirm wall_footprints in inventory (from starting_stock)
2. Execute `extrude_walls` to generate wall_solids (requires 1 work unit)
3. Verify room_boundaries in inventory (from starting_stock)
4. Execute `build_floor_slabs` to create floor_slabs (requires 1 work unit)
5. Confirm door_positions in inventory (from starting_stock)
6. Execute `cut_openings` on wall_solids to produce walls_with_openings (requires 1 work unit)
7. Inspect inventory to confirm presence of:
   - floor_slabs
   - walls_with_openings
   - assembled_plan (from starting_stock)
8. Execute `publish` when all required deliverables are confirmed (zero work units)

## Cautions
- Avoid reprocessing operations already completed in starting_stock
- Door positions must be resolved before cutting openings
- Verify work_units are sufficient for extrusion and cutting operations
- Publication requires explicit verification of all component deliverables in inventory

Current observations and environment feedback always override this skill.
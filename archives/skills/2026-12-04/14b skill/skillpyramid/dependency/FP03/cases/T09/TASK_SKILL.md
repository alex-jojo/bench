# Complete-Floor-Wall-Model Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Model assembly for deliverables requiring both room floors (floor_slabs) and walls with door openings (walls_with_openings).

## Possible Strategies
1. Reuse calibration workflow to generate room boundaries and assembled plan
2. Construct floors using room boundaries
3. Extrude walls from footprints to create solids
4. Resolve door positions before cutting openings
5. Verify all required outputs before final publication

## Retrieved Lessons
- From dependency-fp03-r19: Floor slabs and opened walls are essential for model completeness. Publishing without these outputs will fail.
- From dependency-fp03-r09: Sequential construction of floors and wall openings is required, with floor slabs needing room boundaries.
- From dependency-fp03-r17: Cut openings must follow wall extrusion, and calibration outputs must be reused.

## Execution Checklist
1. [Inspect inventory] Confirm starting_stock contains east_metric and source_sheets
2. [Reuse skill] Execute calibrate-stitch-process-axes-trace-build to generate:
   - assembled_plan
   - wall_network
   - room_boundaries
3. [Build floor slabs] Use build_floor_slabs with room_boundaries input
4. [Construct wall footprints] Use build_wall_footprints
5. [Extrude walls] Use extrude_walls to generate wall_solids
6. [Resolve door positions] Use resolve_door_positions with room_boundaries
7. [Cut openings] Use cut_openings with wall_solids and door_positions
8. [Verify inventory] Confirm presence of floor_slabs and walls_with_openings
9. [Publish model] Use publish when all required outputs are confirmed

## Cautions
- Do not repeat operations that produce listed outputs (e.g., avoid re-running build_floor_slabs if floor_slabs already exists)
- Ensure door positioning (resolve_door_positions) precedes cutting openings
- Verify work units are sufficient for all operations (12 available units should be sufficient)
- Cannot use wall_solids if extrude_walls has not been executed
- Must use inspect to confirm inventory state before final publication

Current observations and environment feedback always override this skill.
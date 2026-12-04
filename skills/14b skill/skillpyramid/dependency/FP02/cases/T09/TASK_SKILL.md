# Complete Floor-Plan Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete floor-plan model containing room floors and walls with all scheduled door openings by executing a minimal sequence of processing operations.

## Possible Strategies
1. Build floor slabs from room boundaries
2. Construct wall footprints from assembled plan
3. Execute atomic wall extrusion and opening sequence
4. Verify all required artifacts before submission

## Retrieved Lessons
- **extrude-walls-cut-openings-sequence**: Provides atomic sequence for wall extrusion and opening cuts (requires wall_network and door_positions)
- **dependency-fp02-r17**: Suggests model assembly workflow with floor slabs and wall-opening sequences
- **dependency-fp02-r04**: Emphasizes inventory verification before submission (requires walls_with_openings, floor_slabs, room_boundaries)

## Execution Checklist
1. [inspect] Confirm starting_stock contains assembled_plan and source_sheets
2. [build_floor_slabs] Generate floor_slabs from room boundaries (requires room_boundaries)
3. [build_wall_footprints] Construct wall_network from assembled_plan
4. [extrude_walls] Generate wall_solids from wall_network
5. [resolve_door_positions] Locate door_positions in model coordinates
6. [cut_openings] Cut scheduled openings in wall_solids to produce walls_with_openings
7. [inspect] Verify inventory contains floor_slabs, walls_with_openings, and room_boundaries
8. [publish] Export complete_model when all required outputs are confirmed

## Cautions
- Avoid reusing prior wall_solids (single-use constraint)
- Ensure door_positions are resolved before cut_openings
- Verify complete_model requirements match inventory before final publish
- Cannot repeat operations that have already been executed
- Must use exactly 12 work units across all operations

Current observations and environment feedback always override this skill.
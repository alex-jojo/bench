# Floor-Plan Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Architectural-modeling: Deliver a complete_model containing room floors and walls with all scheduled door openings, using source_sheets as input.

## Possible Strategies
1. Reuse wall-network-preparation to assemble connected wall geometry
2. Extrude walls to create solids, then cut scheduled openings
3. Trace room boundaries and build floor slabs
4. Verify all required outputs before final publication

## Retrieved Lessons
- From dependency-fp05-r17: Extrude walls (producing wall_solids) must precede cut_openings to generate walls_with_openings
- From dependency-fp05-r03: Build floor_slabs must be executed before submission to complete the model
- From dependency-fp05-r09: Wall network preparation is foundational for all subsequent wall operations

## Execution Checklist
1. Confirm wall_network exists (from wall-network-preparation or starting_stock)
2. Execute extrude_walls to generate wall_solids (requires wall_footprints in starting_stock)
3. Resolve door positions using resolve_door_positions (provides door_positions input for cut_openings)
4. Cut scheduled openings in wall_solids using cut_openings (produces walls_with_openings)
5. Trace room boundaries with trace_rooms (requires wall_network input)
6. Build floor slabs using build_floor_slabs (requires room_boundaries from trace_rooms)
7. Verify inventory contains floor_slabs, walls_with_openings, and room_boundaries
8. Use publish tool only when all required outputs are confirmed

## Cautions
- Cannot repeat operations already in starting_stock (single-use processing)
- Must ensure door_positions are resolved before cut_openings
- Work units and calls are limited resources (12 work units, 14 remaining calls)
- Verify wall_network exists before extruding walls
- Publication will fail without all required outputs in inventory

Current observations and environment feedback always override this skill.
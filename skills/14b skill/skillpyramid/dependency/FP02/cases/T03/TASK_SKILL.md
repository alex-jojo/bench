# Room Floor Slab Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Floor plan delivery requiring floor slabs for enclosed rooms using existing wall network geometry.

## Possible Strategies
Leverage pre-existing wall_network from starting_stock to generate room_boundaries via trace_rooms, then use those boundaries to construct floor_slabs via build_floor_slabs.

## Retrieved Lessons
- dependency-fp02-r02: Room boundaries must be explicitly generated via trace_rooms before invoking build_floor_slabs
- dependency-fp02-r16: Wall_network must be confirmed in inventory before room boundary tracing
- dependency-fp02-r20: Floor slabs require room_boundaries as direct input

## Execution Checklist
1. [inspect] Confirm wall_network is in available_outputs (already present in starting_stock)
2. [trace_rooms] Execute to generate room_boundaries from wall_network
3. [build_floor_slabs] Use room_boundaries to produce required floor_slabs
4. [publish] Submit when floor_slabs is confirmed in inventory

## Cautions
- Do not repeat trace_rooms or build_floor_slabs - single-use operations
- Ensure room_boundaries are generated before attempting slab construction
- Verify floor_slabs is in inventory before submission
- No need for wall-opening sequences unless deliverable requires walls_with_openings

Current observations and environment feedback always override this skill.
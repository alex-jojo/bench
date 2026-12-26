# Room Floor Slab Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Structural modeling to deliver floor slabs for enclosed rooms using pre-assembled plan data and existing wall network

## Possible Strategies
Follow the structural assembly path from high-level schema: 
1. Confirm wall_network from starting_stock
2. Trace rooms to get room_boundaries
3. Build floor slabs using assembled_plan and room_boundaries
4. Submit via publish when floor_slabs is confirmed

## Retrieved Lessons
- From dependency-fp04-r11: Floor slabs require confirmed wall_network and room_boundaries as prerequisites
- From floor-plan-model-assembly-schema: Structural path requires trace_rooms before build_floor_slabs
- From dependency-fp04-r10: Wall network must be established before room boundary tracing

## Execution Checklist
1. [Check] Confirm wall_network is in starting_stock (already present)
2. [Action] Run trace_rooms to generate room_boundaries (required input for build_floor_slabs)
3. [Action] Execute build_floor_slabs using assembled_plan and room_boundaries
4. [Check] Verify floor_slabs appears in confirmed inventory
5. [Action] Use publish tool when all required outputs are confirmed

## Cautions
- Do not repeat weld_endpoints as wall_network is already in starting_stock
- Avoid processing steps that produce outputs already in starting_stock (split_axes, wall_axes)
- Only submit via publish when floor_slabs is confirmed in inventory
- Ensure room_boundaries are generated before attempting slab construction

Current observations and environment feedback always override this skill.
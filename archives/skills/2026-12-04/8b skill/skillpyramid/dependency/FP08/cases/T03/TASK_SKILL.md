# Construct Floor Slabs for Enclosed Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct floor slabs for every enclosed room using pre-processed plan data and sequential operations, ensuring compliance with publication prerequisites.

## Possible Strategies
1. **Build Wall Footprints**: Use existing wall network to define structural boundaries
2. **Trace Room Boundaries**: Identify enclosed spaces from wall footprints
3. **Build Floor Slabs**: Generate slabs using room boundaries
4. **Verify Completion**: Confirm floor_slabs availability before final publication

## Retrieved Lessons
- **Wall Footprint Dependency**: `build_wall_footprints` must precede `trace_rooms` (dependency-fp08-r12)
- **Publication Prerequisite**: `build_floor_slabs` is required before `publish` (dependency-fp08-r03)
- **Sequential Execution**: Wall network → wall footprints → room boundaries → floor slabs (dependency-fp08-r02)

## Execution Checklist
1. **Confirm Wall Footprints**: 
   - If `wall_footprints` not in inventory, execute `build_wall_footprints` using `wall_network` from starting_stock

2. **Trace Room Boundaries**: 
   - Execute `trace_rooms` with `wall_footprints` to generate `room_boundaries`

3. **Build Floor Slabs**: 
   - Run `build_floor_slabs` using `room_boundaries` as input

4. **Verify Completion**: 
   - Use `inspect` to confirm `floor_slabs` is in inventory
   - Ensure remaining work units (12) and calls (14) allow final publication

5. **Final Publication**: 
   - Execute `publish` only when all required outputs (`floor_slabs`, `room_boundaries`, `wall_footprints`) are confirmed

## Cautions
- **Missing Room Boundaries**: Starting stock does not include `room_boundaries`; must be generated via `trace_rooms`
- **Resource Constraints**: 12 work units limit parallel operations; prioritize sequential execution
- **Publication Failure**: Missing `floor_slabs` will cause publication rejection (dependency-fp08-r03)

Current observations and environment feedback always override this skill.
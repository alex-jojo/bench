# Deliver Room Floor Slabs

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for every enclosed room using the supplied drawing fragments and calibration tools, ensuring all required outputs are available before publication.

## Possible Strategies
1. Trace room boundaries from source sheets to define enclosed spaces
2. Build wall footprints and extrude walls to create structural framework
3. Resolve door positions and cut openings in wall solids
4. Construct floor slabs based on completed room boundaries
5. Verify all required outputs before final publication

## Retrieved Lessons
- **Mandatory Floor Slab Construction**: `build_floor_slabs` must execute after wall preparation (extrude_walls → cut_openings) and before publication (dependency-fp06-r03)
- **Dependency Chain**: Requires sequential execution of `trace_rooms` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `build_floor_slabs` (dependency-fp06-r12)
- **Critical Prerequisite**: `room_boundaries` must exist before floor slab construction (dependency-fp06-r19)
- **Publication Requirement**: Final publication depends on confirmed `floor_slabs` output (complete-model-sequence)

## Execution Checklist
1. **Trace Rooms**: Confirm `room_boundaries` exists in inventory (from `trace_rooms`)
2. **Build Wall Footprints**: Execute `build_wall_footprints` if `wall_footprints` missing
3. **Extrude Walls**: Run `extrude_walls` to generate `wall_solids`
4. **Resolve Door Positions**: Use `resolve_door_positions` to determine opening locations
5. **Cut Openings**: Execute `cut_openings` to create `walls_with_openings`
6. **Build Floor Slabs**: Run `build_floor_slabs` only after confirming `room_boundaries` and `walls_with_openings`
7. **Final Inspection**: Use `inspect` to verify `floor_slabs` exists in inventory
8. **Publish**: Execute `publish` when all required outputs (including `floor_slabs`) are confirmed

## Cautions
- Do not execute `build_floor_slabs` without confirmed `room_boundaries` or `walls_with_openings`
- Ensure all prior steps in the dependency chain are completed before floor slab construction
- Verify inventory contains `floor_slabs` before using `publish`
- Avoid redundant operations - each step must be executed exactly once
- If `room_boundaries` are missing, prioritize `trace_rooms` before proceeding

Current observations and environment feedback always override this skill.
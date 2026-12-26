# Floor Slab Generation with Room Boundaries

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for enclosed rooms by analyzing the assembled plan and using room boundaries as input, with minimal processing steps.

## Possible Strategies
1. Use `trace_rooms` on the assembled_plan to identify room boundaries
2. Execute `build_floor_slabs` using the resulting room boundaries
3. Verify deliverable completeness with `inspect` before submission

## Retrieved Lessons
- dependency-fp07-r13: Room boundary processing pipeline for slab generation requires trace_rooms to produce room_boundaries before slab creation
- dependency-fp07-r18: Enclosed room delivery workflow confirms room_boundaries must be generated from assembled_plan before slab generation
- dependency-fp07-r10: Plan assembly confirms trace_rooms is required to define spatial structure before final publication

## Execution Checklist
1. Confirm assembled_plan is available in inventory
2. Execute `trace_rooms` to produce room_boundaries
3. Use `build_floor_slabs` with room_boundaries as input
4. Use `inspect` to verify floor_slabs is in inventory
5. Execute `publish` when deliverable is complete

## Cautions
- Ensure trace_rooms completes successfully before attempting slab generation
- Verify assembled_plan validity before room boundary extraction
- Avoid recalibrating existing metric data in starting_stock
- Do not repeat processing steps that have already been completed

Current observations and environment feedback always override this skill.
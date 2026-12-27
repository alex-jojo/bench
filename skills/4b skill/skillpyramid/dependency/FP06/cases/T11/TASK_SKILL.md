# Build Room Floor Slabs

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for every enclosed room using the assembled plan and required processing tools.

## Possible Strategies
1. **Confirm available plan data**: Use the existing `assembled_plan` to trace room boundaries.
2. **Trace room boundaries**: Extract room boundaries from the plan to define slab locations.
3. **Generate floor slabs**: Use room boundaries to explicitly build floor slabs via the `build_floor_slabs` tool.

## Retrieved Lessons
- **dependency-fp06-r09**: Floor slabs must be explicitly generated via `build_floor_slabs` since they are not pre-existing in the starting stock.
- **dependency-fp06-r10**: Room boundaries must be traced before slab generation to ensure geometric alignment.
- **dependency-fp06-r03**: `build_floor_slabs` is the sole tool for producing `floor_slabs`, and its omission directly causes task failure.

## Execution Checklist
- **Trace rooms**: Use `trace_rooms` to extract `room_boundaries` from the `assembled_plan`.
- **Build floor slabs**: Call `build_floor_slabs` to generate `floor_slabs` using the traced room boundaries.
- **Confirm availability**: Verify `floor_slabs` is in `available_outputs` after processing.
- **Publish**: Use `publish` only when all required artifacts (including `floor_slabs`) are confirmed in the inventory.

## Cautions
- **Order dependency**: Always trace rooms before building slabs to ensure geometric consistency.
- **Avoid redundant calibrations**: `assembled_plan` is already available, so skip calibrations like `calibrate_mosaic` or `stitch_sheets`.
- **Explicit tool use**: `build_floor_slabs` must be called directly, as `floor_slabs` are not pre-existing in the starting stock.
- **Publication trigger**: `publish` is only valid when all required outputs (e.g., `floor_slabs`, `room_boundaries`) are confirmed in the inventory.

Current observations and environment feedback always override this skill.
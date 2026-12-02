# Prepare Walls with Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `walls_with_openings` by sequentially extruding walls, resolving door positions, and cutting openings in wall solids.

## Possible Strategies
1. Verify prerequisite outputs (`wall_solids`, `door_positions`) are available
2. Execute `cut_openings` to create openings in wall solids
3. Confirm `walls_with_openings` meets deliverable criteria before publishing

## Retrieved Lessons
- **Wall Network Preparation**: Requires `split_axes` and `wall_axes` from starting stock (dependency-fp07-r14)
- **Door Position Resolution**: Must occur before cutting openings (dependency-fp07-r04)
- **Sequential Execution**: `extrude_walls` → `resolve_door_positions` → `cut_openings` (dependency-fp07-r10)

## Execution Checklist
- **Check Inventory**: Confirm `wall_solids` and `door_positions` are available
  - If missing: 
    - Run `extrude_walls` to generate `wall_solids` from existing wall footprints
    - Execute `resolve_door_positions` using `room_boundaries` (derived from `assembled_plan`)
- **Cut Openings**: 
  - Use `cut_openings` with `wall_solids` and `door_positions` to produce `walls_with_openings`
- **Final Verification**: 
  - Confirm `walls_with_openings` is in inventory
  - Ensure all required outputs match the target deliverable

## Cautions
- Requires `wall_solids` and `door_positions` as prerequisites
- Calibration steps may be needed if alignment issues arise
- Cannot proceed without complete wall network preparation
- Use `inspect` to verify intermediate outputs before proceeding

Current observations and environment feedback always override this skill.
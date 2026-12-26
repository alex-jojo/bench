# Floor-Plan Model Completion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate a complete building model with walls and floors, reusing foundational wall network and room boundary generation

## Possible Strategies
Build floor slabs, extrude walls from footprints, cut openings using door positions, and publish when all components are assembled

## Retrieved Lessons
- dependency-fp08-r16: Reuse existing wall network and room boundaries from starting stock
- dependency-fp08-r05: Ensure door positions are resolved before cutting wall openings
- wall-network-and-room-boundary-generation: Maintain geometric continuity between walls and room boundaries

## Execution Checklist
1. Confirm wall_footprints exists in inventory (already present in starting_stock)
2. Generate full-height wall solids by executing `extrude_walls` (requires wall_footprints)
3. Verify wall_solids is confirmed in inventory
4. Cut scheduled openings in wall_solids using `cut_openings` (requires door_positions from starting_stock)
5. Confirm walls_with_openings is in inventory
6. Build room floor slabs using `build_floor_slabs` (requires room_boundaries from starting_stock)
7. Confirm floor_slabs is in inventory
8. Use `publish` only when both floor_slabs and walls_with_openings are confirmed in inventory

## Cautions
- Do not reprocess already-completed operations like stitch_sheets or calibrate_mosaic
- Ensure door_positions are validated before cut_openings
- Verify wall_solids exist before cutting openings
- Only use `publish` when all required outputs are confirmed

Current observations and environment feedback always override this skill.
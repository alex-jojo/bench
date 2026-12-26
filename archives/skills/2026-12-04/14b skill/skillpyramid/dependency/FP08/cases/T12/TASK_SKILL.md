# Assemble Complete Floor-Plan Model

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Architectural-model-completion: Deliver a `complete_model` with `floor_slabs` and `walls_with_openings` using preprocessed components from starting_stock.

## Possible Strategies
1. Process wall_network and room_boundaries (already in starting_stock)
2. Generate wall_solids via extrude_walls using wall_footprints
3. Build floor_slabs based on room_boundaries
4. Cut openings in wall_solids using pre-resolved door_positions
5. Confirm required outputs before submission

## Retrieved Lessons
- **assemble-complete-floor-plan-model**: Sequential processing of wall geometry (split_intersections → weld_endpoints) precedes floor slab generation.
- **dependency-fp08-r20**: `build_floor_slabs` must precede `extrude_walls` to ensure spatial coherence.
- **dependency-fp08-r05**: `resolve_door_positions` must precede `cut_openings` to align openings with model coordinates.
- **dependency-fp08-r16**: Submission requires `floor_slabs` and `walls_with_openings` to be confirmed in inventory.

## Execution Checklist
- [ ] Confirm `wall_network` and `room_boundaries` are in starting_stock
- [ ] Execute `build_floor_slabs` (requires `room_boundaries`)
- [ ] Execute `extrude_walls` (requires `wall_footprints`)
- [ ] Execute `cut_openings` (requires `wall_solids` and `door_positions`)
- [ ] Verify `floor_slabs` and `walls_with_openings` are in available_outputs
- [ ] Use `publish` only when both required outputs are confirmed

## Cautions
- Cannot reuse operations already in starting_stock (e.g., `stitch_sheets`, `calibrate_mosaic`)
- Must ensure `door_positions` are correctly aligned with `wall_solids` before cutting
- Submission requires exact output match to `complete_model` specification
- Repeating operations or skipping dependencies permanently voids the candidate

Current observations and environment feedback always override this skill.
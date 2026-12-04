# Assemble Complete Floor-Plan Model

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Architectural model assembly for delivering complete floor-plan models with room floors and walls containing scheduled door openings, leveraging preprocessed room boundaries and wall network topology.

## Possible Strategies
1. Use pre-existing room boundaries from starting_stock to generate floor slabs
2. Extrude wall footprints into full-height solids using wall network data
3. Position door openings using pre-registered door_positions
4. Cut openings into wall solids following sequential processing
5. Verify all required components before final publication

## Retrieved Lessons
- Room boundary generation from wall network topology (generate-room-boundaries)
- Model assembly with boundary reuse patterns (dependency-fp11-r18)
- Wall opening workflow integration (dependency-fp11-r16)

## Execution Checklist
1. Confirm `room_boundaries` exists in starting_stock
2. Execute `build_floor_slabs` using room boundaries to create floor slabs
3. Execute `extrude_walls` to generate full-height wall solids from wall footprints
4. Use pre-registered `door_positions` to position openings
5. Execute `cut_openings` to finalize wall solids with door cutouts
6. Verify presence of `floor_slabs` and `walls_with_openings` in inventory
7. Execute `publish` to deliver complete_model

## Cautions
- Do not reprocess already-validated room boundaries or wall network topology
- Ensure door_positions align with wall_network geometry before cutting openings
- Verify wall_footprints are correctly extruded before modifying with openings
- Confirm all required outputs are present in inventory before final submission
- Avoid recalibrating already-processed fragments (east_metric/west_metric)

Current observations and environment feedback always override this skill.
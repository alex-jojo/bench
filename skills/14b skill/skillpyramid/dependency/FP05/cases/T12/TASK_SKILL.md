# Floor-Plan Model Assembly with Door Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete floor-plan model (complete_model) by integrating pre-constructed wall networks, floor slabs, and door openings using existing inventory artifacts.

## Possible Strategies
Reuse pre-constructed wall_network and calibrate_mosaic outputs to generate walls_with_openings and floor_slabs through extrusion, cutting, and slab construction, then finalize with publication.

## Retrieved Lessons
- **wall-network-construction**: Connected wall network is foundational for accurate openings
- **dependency-fp05-r09**: Requires door positions to be aligned with wall network
- **dependency-fp05-r16**: Emphasizes reusing existing network to avoid redundant processing

## Execution Checklist
1. **Inspect** available_outputs to confirm presence of wall_footprints, wall_network, door_positions, and room_boundaries
2. **Extrude walls** (`extrude_walls`) using wall_footprints to produce wall_solids
3. **Cut openings** (`cut_openings`) using wall_solids and door_positions to produce walls_with_openings
4. **Build floor slabs** (`build_floor_slabs`) using room_boundaries to produce floor_slabs
5. **Verify** inventory contains both walls_with_openings and floor_slabs
6. **Publish** (`publish`) when all required artifacts are confirmed

## Cautions
- Do not reprocess already completed operations like wall_network construction
- Verify door_positions align with current wall_solids before cutting openings
- Ensure work_units are sufficient for remaining operations (12 available)
- Cannot reuse incomplete or unvalidated wall_axes inputs
- Output is irreversibly consumed by downstream operations

Current observations and environment feedback always override this skill.
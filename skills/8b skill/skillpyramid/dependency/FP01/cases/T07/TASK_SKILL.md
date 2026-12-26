# Wall Openings Delivery Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver walls_with_openings by sequentially processing fragmented drawings, resolving door positions, and cutting openings in wall solids.

## Possible Strategies
1. Use west_metric calibration from starting stock
2. Extract wall axes from source sheets
3. Split intersections and weld endpoints to form wall network
4. Build wall footprints and extrude walls to create solids
5. Resolve door positions using metric data
6. Cut openings in wall solids to produce final output

## Retrieved Lessons
- **Dependency-fp01-r14**: Wall openings require sequential processing of axes, intersections, and door positions
- **Dependency-fp01-r18**: Valid workflow includes split_intersections → weld_endpoints → build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings
- **Dependency-fp01-r09**: Publication requires all intermediate outputs (wall_network, wall_solids, door_positions)

## Execution Checklist
1. **Confirm west_metric availability** from starting stock
2. **Extract wall axes** (`extract_wall_axes`) from source sheets
3. **Split intersections** (`split_intersections`) to resolve axis crossings
4. **Weld endpoints** (`weld_endpoints`) to form continuous wall network
5. **Build wall footprints** (`build_wall_footprints`) from network
6. **Extrude walls** (`extrude_walls`) to create full-height solids
7. **Resolve door positions** (`resolve_door_positions`) using metric data
8. **Cut openings** (`cut_openings`) in wall solids
9. **Publish** (`publish`) final output when all required outputs are present

## Cautions
- Requires west_metric in starting stock
- Depends on source_sheets for wall footprints
- Publication fails without complete deliverables (walls_with_openings)
- Cannot skip door position resolution (resolve_door_positions)
- Ensure all intermediate outputs are available before final step
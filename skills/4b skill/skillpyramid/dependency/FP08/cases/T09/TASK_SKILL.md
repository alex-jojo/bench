# Construct Complete Floor-Plan Model

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Unify sequential wall and room processing to assemble a complete floor-plan model requiring systematic integration of structural elements (walls, floors) with spatial organization (rooms, door openings).

## Possible Strategies
Leverage existing `assembled_plan` and `source_sheets` as foundation. Sequentially process wall and floor components, resolve door openings, and finalize calibration workflows to meet deliverable requirements.

## Retrieved Lessons
- **construct-floor-plan-model**: Sequential integration of structural and spatial components.
- **sequential-integration-of-structural-and-spatial-components**: Component coordination through defined workflows.
- **dependency-fp08-r13**: Targeted resource management for final model calibration.

## Execution Checklist
1. **Extract wall axes** (`extract_wall_axes`) to establish spatial framework.  
2. **Split intersections** (`split_intersections`) to define wall junctions.  
3. **Weld endpoints** (`weld_endpoints`) to create coherent wall networks.  
4. **Build wall footprints** (`build_wall_footprints`) and **extrude walls** (`extrude_walls`) for structural base.  
5. **Trace rooms** (`trace_rooms`) to identify enclosed spaces and boundaries.  
6. **Build floor slabs** (`build_floor_slabs`) to define room floors.  
7. **Resolve door positions** (`resolve_door_positions`) to locate scheduled openings.  
8. **Cut openings** (`cut_openings`) to integrate door placements into walls.  
9. **Publish** (`publish`) only when all required artifacts (`floor_slabs`, `walls_with_openings`, `metric_mosaic`) are confirmed in the inventory.  

## Cautions
- Avoid redundant processing (e.g., reusing `calibrate_east_sheet`/`calibrate_west_sheet` if `assembled_plan` is already in starting stock).  
- Ensure `door_positions` are resolved before final calibration steps.  
- Monitor work units across calibration and construction phases to avoid exceeding resource limits.  
- Confirm `metric_mosaic` is generated via `calibrate_mosaic` if final calibration is required, but skip if `assembled_plan` is pre-existing.  

Current observations and environment feedback always override this skill.
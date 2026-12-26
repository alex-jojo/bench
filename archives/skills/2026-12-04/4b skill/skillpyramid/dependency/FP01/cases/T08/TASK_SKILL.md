# Deliver Room Floor Slabs

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To deliver floor slabs for every enclosed room by sequentially calibrating fragments, resolving spatial relationships, and constructing slabs in a validated workflow.

## Possible Strategies
1. **Trace room boundaries** to identify enclosed spaces.  
2. **Calibrate east/west fragments** to unify coordinate systems.  
3. **Extract and split wall axes** to define structural relationships.  
4. **Weld endpoints** to create continuous wall networks.  
5. **Extrude walls** into full-height solids.  
6. **Resolve door positions** to map openings to model coordinates.  
7. **Cut openings** in walls to finalize structural details.  
8. **Build floor slabs** for all identified rooms.  
9. **Publish** the final deliverable when all artifacts are confirmed.  

## Retrieved Lessons
- **Stitch sheets** (complete-model-construction): Combine fragments into a unified plan.  
- **Weld endpoints** (dependency-fp01-r01): Ensure wall continuity before resolving doors.  
- **Trace rooms → extrude walls → cut openings** (dependency-fp01-r02): Validate room boundaries before slab construction.  
- **Resolve door positions** (dependency-fp01-r16): Requires split_axes and wall_network for accurate mapping.  

## Execution Checklist
- **Trace rooms** to confirm room boundaries (`trace_rooms`).  
- **Calibrate east and west sheets** (`calibrate_east_sheet`, `calibrate_west_sheet`).  
- **Stitch sheets** into an assembled plan (`stitch_sheets`).  
- **Extract wall axes** (`extract_wall_axes`) and **split intersections** (`split_intersections`).  
- **Weld endpoints** (`weld_endpoints`) to form wall networks.  
- **Build wall footprints** (`build_wall_footprints`) and **extrude walls** (`extrude_walls`).  
- **Resolve door positions** (`resolve_door_positions`).  
- **Cut openings** (`cut_openings`) in wall solids.  
- **Build floor slabs** (`build_floor_slabs`).  
- **Publish** (`publish`) only when `floor_slabs` is confirmed in the inventory.  

## Cautions
- **Avoid duplicate processing**: Do not repeat steps like `extrude_walls` after `wall_solids` is already present.  
- **Verify resource availability**: Ensure sufficient work units and calls before calibration or slab construction.  
- **Confirm room boundaries**: Ensure `trace_rooms` captures all enclosed spaces before building slabs.  
- **Order dependency**: `resolve_door_positions` requires `wall_network` (from `weld_endpoints`) and `assembled_plan` (from `stitch_sheets`).  

Current observations and environment feedback always override this skill.
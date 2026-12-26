# Wall Openings Delivery Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver walls with scheduled openings cut by sequentially extruding walls from footprints, resolving door positions using metric calibration, and cutting openings.

## Possible Strategies
1. **Build wall footprints** to establish foundational wall geometry.
2. **Extrude walls** into full-height solids using the footprints.
3. **Resolve door positions** using the available west metric calibration.
4. **Cut openings** in wall solids using resolved door positions.
5. **Publish** the final `walls_with_openings` output once all prerequisites are met.

## Retrieved Lessons
- **Dependency-fp11-r19**: Door openings require resolving positions and cutting walls. This skill follows the critical sequence: `trace_rooms → resolve_door_positions → cut_openings`, though `trace_rooms` is omitted here due to missing `room_boundaries` in starting stock.
- **Dependency-fp11-r10**: Wall construction hierarchy mandates `build_wall_footprints → extrude_walls` before door processing. This ensures wall solids are available for opening cuts.
- **Dependency-fp11-r02**: While floor slabs are a precondition for full model completion, this task focuses solely on walls with openings, so `build_floor_slabs` is skipped.

## Execution Checklist
1. **Confirm starting inventory**: Ensure `source_sheets` and `west_metric` are available (already in starting stock).  
2. **Build wall footprints**: Use `build_wall_footprints` to generate `wall_footprints`.  
3. **Extrude walls**: Apply `extrude_walls` to create `wall_solids` from `wall_footprints`.  
4. **Resolve door positions**: Use `resolve_door_positions` with `west_metric` to produce `door_positions`.  
5. **Cut openings**: Execute `cut_openings` with `wall_solids` and `door_positions` to generate `walls_with_openings`.  
6. **Publish**: Use `publish` only when `walls_with_openings` is confirmed in inventory and work units remain sufficient (initially 12 units; 1 call for `publish`).  

## Cautions
- **Missing dependencies**: If `wall_footprints` or `west_metric` are absent, backtrack to build them.  
- **Work unit limits**: Monitor remaining work units (initially 12). `cut_openings` and `publish` consume 1 unit each.  
- **Inventory validation**: Ensure `wall_solids` and `door_positions` are present before cutting openings.  
- **No floor slabs**: This workflow excludes `build_floor_slabs` as the target is limited to walls with openings, not a full model.  

Current observations and environment feedback always override this skill.
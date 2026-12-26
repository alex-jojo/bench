# Floor-Plan Model Assembly  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Assemble a complete floor-plan model (`complete_model`) containing room floors and walls with all scheduled door openings, using calibrated geometry from source sheets.  

## Possible Strategies  
Follow the canonical workflow: calibrate source fragments, assemble plan, extract/process wall axes, build wall network, extrude walls, resolve door positions, cut openings, build floor slabs, and verify inventory before publication.  

## Retrieved Lessons  
- **floor-plan-model-assembly-composition**: Sequential orchestration of wall network creation, extrusion, door positioning, and floor slab generation is critical.  
- **dependency-fp06-r03**: `build_floor_slabs` must be explicitly executed to satisfy deliverable requirements (omission causes publication rejection).  
- **floor-plan-model-assembly-pipeline**: Canonical sequence includes `extrude_walls` → `resolve_door_positions` → `cut_openings` → `trace_rooms` → `build_floor_slabs`.  
- **dependency-fp06-r16**: `publish` requires both `floor_slabs` and `walls_with_openings` in inventory.  

## Execution Checklist  
1. **Verify starting_stock**: Confirm `assembled_plan` and `metric_mosaic` are available (from source sheets).  
2. **Extract wall axes**: Use `extract_wall_axes` to generate `wall_axes`.  
3. **Split intersections**: Apply `split_intersections` to `wall_axes`, producing `split_axes`.  
4. **Weld endpoints**: Execute `weld_endpoints` on `split_axes` to create `wall_network`.  
5. **Build wall footprints**: Use `build_wall_footprints` to generate `wall_footprints`.  
6. **Extrude walls**: Run `extrude_walls` to produce `wall_solids` (required for door positioning).  
7. **Resolve door positions**: Use `resolve_door_positions` on `wall_solids` to generate `door_positions`.  
8. **Cut openings**: Apply `cut_openings` to `wall_solids` using `door_positions`, producing `walls_with_openings`.  
9. **Trace rooms**: Execute `trace_rooms` to identify `room_boundaries` (required for floor slabs).  
10. **Build floor slabs**: Run `build_floor_slabs` using `room_boundaries` to generate `floor_slabs`.  
11. **Verify inventory**: Confirm `floor_slabs` and `walls_with_openings` are present.  
12. **Publish**: Use `publish` to export the `complete_model`.  

## Cautions  
- **Single-use processing**: Repeating steps like `extrude_walls` or `cut_openings` voids the work order.  
- **Inventory checks**: Ensure `metric_mosaic` is available before wall-axis processing; confirm `floor_slabs` and `walls_with_openings` before `publish`.  
- **Resource constraints**: With `work_units=12` and `remaining_calls=14`, prioritize efficient sequencing (e.g., avoid redundant inspections).  
- **Dependency order**: `resolve_door_positions` must precede `cut_openings`; `trace_rooms` must precede `build_floor_slabs`.  

Current observations and environment feedback always override this skill.
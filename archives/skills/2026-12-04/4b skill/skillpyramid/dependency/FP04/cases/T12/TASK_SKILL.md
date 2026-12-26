# Complete Floor-Plan Model

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete floor-plan model by integrating floor slabs, wall structures, and scheduled door openings using precomputed spatial data and available drawing fragments.

## Possible Strategies
1. **Construct floor slabs** using room boundaries from the starting stock.  
2. **Build wall footprints** and generate full-height wall solids.  
3. **Resolve door positions** in model coordinates.  
4. **Cut scheduled openings** in wall solids to accommodate door positions.  
5. **Confirm all artifacts** (floor_slabs, wall_solids, walls_with_openings) before publishing.  

## Retrieved Lessons
- **Spatial decomposition**: Use `wall_axes` and `wall_network` to define wall relationships.  
- **Starting stock integration**: Leverage `assembled_plan`, `metric_mosaic`, and `room_boundaries` as inputs.  
- **Resource management**: Use 1 work unit per step, ensuring no redundant processing.  

## Execution Checklist
1. **Inspect** the current inventory to confirm `wall_axes`, `wall_network`, and `room_boundaries` are available.  
2. **Build floor slabs** using `room_boundaries` to generate `floor_slabs`.  
3. **Build wall footprints** and **extrude walls** to create `wall_solids`.  
4. **Resolve door positions** with `door_positions` to define opening locations.  
5. **Cut openings** in `wall_solids` to produce `walls_with_openings`.  
6. **Publish** only after confirming `floor_slabs`, `wall_solids`, and `walls_with_openings` are in the inventory.  

## Cautions
- Avoid repeating completed processing steps (e.g., reusing `wall_solids` for multiple operations).  
- Ensure `door_positions` are resolved before cutting openings.  
- Confirm all required artifacts are present in the inventory before calling `publish`.  
- Do not use calibration tools (`calibrate_east_sheet`, `calibrate_west_sheet`) unless explicitly required.  

Current observations and environment feedback always override this skill.
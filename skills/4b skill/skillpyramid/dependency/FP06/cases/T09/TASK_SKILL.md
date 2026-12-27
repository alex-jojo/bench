# Complete Floor and Wall Model

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Complete the architectural model by integrating floor slabs, wall structures, and scheduled door openings, leveraging starting stock and required tools.

## Possible Strategies
1. **Calibrate the assembled drawing** (if metric_mosaic is not pre-existing) to align fragments.  
2. **Resolve door positions** to locate openings in model coordinates.  
3. **Cut wall openings** to create openings in wall solids.  
4. **Build floor slabs** to finalize floor structures.  
5. **Extrude walls** to generate full-height wall solids.  
6. **Publish** the final model once all artifacts are confirmed.

## Retrieved Lessons
- **dependency-fp06-r03**: Floor slabs must be explicitly built if not pre-existing in starting stock.  
- **dependency-fp06-r10**: Resolve door positions before cutting openings to ensure alignment.  
- **dependency-fp06-r16**: Sequence of extrude_walls → resolve_door_positions → cut_openings → build_floor_slabs ensures completeness.  

## Execution Checklist
- **Resolve door positions** (`resolve_door_positions`) to generate `door_positions`.  
- **Cut openings** (`cut_openings`) in wall solids to produce `walls_with_openings`.  
- **Build floor slabs** (`build_floor_slabs`) to create `floor_slabs`.  
- **Extrude walls** (`extrude_walls`) to generate `wall_solids`.  
- **Publish** (`publish`) only when all required artifacts (`floor_slabs`, `wall_solids`, `door_positions`, `assembled_plan`) are confirmed in inventory.  

## Cautions
- **Avoid redundant calibrations**: If `metric_mosaic` is already in starting stock, skip `calibrate_mosaic`.  
- **Ensure alignment**: Door positions must match wall axes to prevent structural inconsistencies.  
- **Monitor work units**: Use `inspect` to track remaining resources before critical steps.  
- **Single-use processing**: Do not repeat steps like `extrude_walls` or `build_floor_slabs` once completed.  

Current observations and environment feedback always override this skill.
# Complete Model Assembly with Door Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model with integrated floor slabs, wall solids, and door openings from fragmented source sheets, ensuring all required outputs are present before final submission.

## Possible Strategies
1. **Sequential Construction**: Build foundational elements (floors, walls) before adding functional components (door openings).  
2. **Dependency Verification**: Ensure prerequisites like `wall_solids` exist before resolving door positions or cutting openings.  
3. **Calibration Omission**: Skip east/west sheet calibration if `assembled_plan` and `metric_mosaic` are already in starting stock.  
4. **Final Validation**: Confirm all required outputs (`floor_slabs`, `walls_with_openings`, `assembled_plan`) are present before publishing.

## Retrieved Lessons
- **Dependency-fp08-r20**: `build_floor_slabs` must precede wall extrusion; `cut_openings` requires `door_positions`.  
- **Complete-model-assembly-workflow**: Trace rooms after extruding walls, build floors post-room boundaries.  
- **Dependency-fp08-r16**: Validate `wall_solids` for room tracing and floor slab construction.  
- **Dependency-fp08-r13**: Ensure `wall_network` is available for wall extrusion and door position resolution.  

## Execution Checklist
- **Check Starting Stock**: Confirm `source_sheets` are available.  
- **Build Floor Slabs**: Use `build_floor_slabs` to create `floor_slabs`.  
- **Extrude Walls**: Run `extrude_walls` to generate `wall_solids` from `wall_footprints`.  
- **Trace Rooms**: Execute `trace_rooms` on `wall_solids` to produce `room_boundaries`.  
- **Resolve Door Positions**: Use `resolve_door_positions` on `wall_solids` to get `door_positions`.  
- **Cut Openings**: Apply `cut_openings` with `door_positions` to create `walls_with_openings`.  
- **Inspect Inventory**: Verify `floor_slabs`, `walls_with_openings`, and `assembled_plan` are present.  
- **Publish Model**: Use `publish` only when all required outputs are confirmed in inventory.  

## Cautions
- **Resource Limits**: Monitor work units (12 available) to avoid exceeding limits.  
- **Dependency Risks**: Skipping calibration steps may cause alignment issues if `assembled_plan` is not pre-calibrated.  
- **No Repeats**: Avoid reusing completed operations like `extrude_walls` or `build_floor_slabs`.  
- **Order Sensitivity**: `resolve_door_positions` must precede `cut_openings`; reverse order causes failure.  

Current observations and environment feedback always override this skill.
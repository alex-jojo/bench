# Complete Floor-Plan Model Assembly Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct a complete floor-plan model with walls, door openings, room boundaries, and floor slabs using the provided assembled drawing and starting stock.

## Possible Strategies
1. Extract wall axes from the assembled plan
2. Split axes at intersections to create a structured wall network
3. Weld endpoints to form continuous wall structures
4. Build wall footprints and extrude them into 3D wall solids
5. Resolve door positions using model coordinates
6. Cut openings in wall solids based on door positions
7. Trace room boundaries using updated wall configurations
8. Build floor slabs aligned with room boundaries
9. Calibrate the assembled drawing for final metric alignment

## Retrieved Lessons
- **Mandatory Floor Slab Construction**: `build_floor_slabs` must execute after `trace_rooms` and before `publish` (from dependency-fp06-r03)
- **Door Openings Workflow**: `resolve_door_positions` must precede `cut_openings` (from dependency-fp06-r05)
- **Wall Network Requirements**: `extract_wall_axes → split_intersections → weld_endpoints` creates necessary wall structure (from dependency-fp06-r05)
- **Final Calibration**: `calibrate_mosaic` requires complete spatial elements before final publication (from complete-model-sequence)

## Execution Checklist
1. **Extract Wall Axes**: Use `extract_wall_axes` to create wall axes from assembled_plan
2. **Split Intersections**: Run `split_intersections` to prepare axes for endpoint welding
3. **Weld Endpoints**: Execute `weld_endpoints` to form continuous wall network
4. **Build Wall Footprints**: Use `build_wall_footprints` to create base wall outlines
5. **Extrude Walls**: Run `extrude_walls` to generate 3D wall solids
6. **Resolve Door Positions**: Execute `resolve_door_positions` to determine opening locations
7. **Cut Openings**: Use `cut_openings` to create walls_with_openings
8. **Trace Rooms**: Run `trace_rooms` to define room boundaries
9. **Build Floor Slabs**: Execute `build_floor_slabs` to create finished flooring
10. **Calibrate Mosaic**: Use `calibrate_mosaic` to align assembled drawing
11. **Publish Model**: Finalize with `publish` when all artifacts are confirmed

## Cautions
- Missing inputs will void the workflow (e.g., `wall_solids` required for `cut_openings`)
- Cannot reorder critical steps (e.g., `extrude_walls` before `cut_openings`)
- Calibration requires all spatial elements to be complete
- Final publish requires walls_with_openings, room_boundaries, and floor_slabs
- Starting_stock includes assembled_plan and source_sheets but lacks floor_slabs and room_boundaries

Current observations and environment feedback always override this skill.
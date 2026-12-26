# Floor Slab Construction Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for all enclosed rooms using a validated sequence of processing steps, ensuring metric consistency and spatial accuracy.

## Possible Strategies
1. Assemble fragmented drawings into a unified plan
2. Calibrate the assembled plan for metric accuracy
3. Extract and process wall geometry
4. Trace room boundaries
5. Construct floor slabs using validated spatial data

## Retrieved Lessons
- **Calibration First**: Must calibrate assembled fragments (`stitch_sheets` → `calibrate_mosaic`) before tracing rooms (from dependency-fp08-r15)
- **Wall Network Dependency**: Requires `extract_wall_axes` → `split_intersections` → `weld_endpoints` to create valid wall networks (from dependency-fp08-r02)
- **Room Boundaries**: Must trace rooms (`trace_rooms`) before building floor slabs (from dependency-fp08-r08)
- **Final Validation**: Requires `inspect` to confirm all intermediate outputs are present before `publish` (from dependency-fp08-r16)

## Execution Checklist
1. **Assemble Plan**: 
   - Use `stitch_sheets` to combine source_sheets into assembled_plan
   - Verify assembled_plan is in available_outputs

2. **Calibrate Metrics**: 
   - Execute `calibrate_mosaic` on assembled_plan
   - Confirm east_metric and west_metric are available

3. **Process Wall Geometry**: 
   - Run `extract_wall_axes` to get wall_axes
   - Use `split_intersections` on wall_axes to create split_axes
   - Apply `weld_endpoints` to form wall_network

4. **Create Wall Footprints**: 
   - Execute `build_wall_footprints` to generate wall_footprints
   - Verify wall_footprints is in available_outputs

5. **Trace Room Boundaries**: 
   - Run `trace_rooms` to identify room_boundaries
   - Confirm room_boundaries is available

6. **Construct Floor Slabs**: 
   - Execute `build_floor_slabs` to produce floor_slabs
   - Verify floor_slabs is in available_outputs

7. **Final Validation**: 
   - Use `inspect` to confirm all required outputs (floor_slabs, room_boundaries, wall_network, etc.) are present
   - Ensure no missing dependencies (e.g., wall_solids or door_positions if required)

8. **Submit Deliverable**: 
   - Use `publish` to export floor_slabs as the final deliverable

## Cautions
- **Calibration Critical**: Missing calibration steps (e.g., `calibrate_mosaic`) will invalidate spatial relationships
- **Single Use**: Once floor_slabs are generated, they cannot be rebuilt
- **Dependency Chain**: Omitting any step (e.g., `trace_rooms`) will prevent successful slab construction
- **Resource Limits**: Monitor work_units (max 12) and remaining_calls (max 14) to avoid exceeding limits

Current observations and environment feedback always override this skill.
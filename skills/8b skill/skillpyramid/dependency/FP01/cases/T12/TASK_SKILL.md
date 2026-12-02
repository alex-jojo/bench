# Complete Floor-Wall Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model with calibrated drawings, structural walls, and door openings by sequentially processing available tools and verifying intermediate outputs.

## Possible Strategies
1. Calibrate east/west fragments for metric alignment
2. Split wall axes at intersections
3. Weld coincident endpoints into network
4. Extrude footprints into 3D wall solids
5. Resolve door positions using openings
6. Build floor slabs from room boundaries

## Retrieved Lessons
- **Calibration First**: Use `calibrate_east_sheet` and `calibrate_west_sheet` before stitching sheets (validated by modularized-floor-plan-assembly-schema)
- **Network Dependency**: `split_intersections` → `weld_endpoints` → `trace_rooms` (from dependency-fp01-r16)
- **Wall Sequence**: `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` (from dependency-fp01-r14)
- **Floor Requirements**: `trace_rooms` → `build_floor_slabs` (from dependency-fp01-r12)

## Execution Checklist
- [ ] Confirm `assembled_plan` exists (from starting_stock)
- [ ] Execute `extract_wall_axes` to generate wall axes
- [ ] Run `split_intersections` to create split_axes
- [ ] Use `weld_endpoints` to form wall_network
- [ ] Perform `build_wall_footprints` to create wall footprints
- [ ] Run `extrude_walls` to generate wall_solids
- [ ] Execute `resolve_door_positions` to determine door_positions
- [ ] Run `cut_openings` to produce walls_with_openings
- [ ] Use `trace_rooms` to generate room_boundaries
- [ ] Execute `build_floor_slabs` using room_boundaries
- [ ] Verify all required outputs (floor_slabs, walls_with_openings, room_boundaries) are present
- [ ] Use `publish` to submit complete_model

## Cautions
- Missing `assembled_plan` or `wall_network` will block subsequent steps
- Repeating operations (e.g., recalibrating) voids the candidate
- `build_floor_slabs` requires both `room_boundaries` and `wall_network`
- Final submission requires all artifacts in inventory

Current observations and environment feedback always override this skill.
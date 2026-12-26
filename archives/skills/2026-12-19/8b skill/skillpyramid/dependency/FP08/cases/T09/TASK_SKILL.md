# Complete Room Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model with defined rooms, floor slabs, and walls with scheduled door openings by following sequential dependency steps.

## Possible Strategies
1. Calibrate the assembled drawing fragments to establish a common metric frame
2. Construct wall footprints and extrude to full height
3. Resolve door opening positions using model coordinates
4. Cut openings in wall solids
5. Ensure all required outputs are available for publication

## Retrieved Lessons
- **Floor Slabs Precedence**: `build_floor_slabs` must occur after `trace_rooms` to align floor areas with room boundaries (dependency-fp08-r03)
- **Wall Openings Sequence**: `resolve_door_positions` must precede `cut_openings` to provide coordinates for openings (dependency-fp08-r05)
- **Dependency Chain**: Strict order of wall network → room boundaries → floor slabs → wall extrusion → door openings (complete-model-assembly-chain)

## Execution Checklist
- [ ] Confirm `assembled_plan` and `source_sheets` are in starting_stock
- [ ] Calibrate assembled drawing using `calibrate_mosaic` (if not already calibrated)
- [ ] Create wall network with `weld_endpoints` and `build_wall_footprints`
- [ ] Extrude walls to full height with `extrude_walls` (requires `wall_footprints` and `wall_network`)
- [ ] Trace room boundaries with `trace_rooms` (requires `wall_solids`)
- [ ] Build floor slabs with `build_floor_slabs` (requires `room_boundaries`)
- [ ] Resolve door positions with `resolve_door_positions` (requires `wall_solids`)
- [ ] Cut openings in walls with `cut_openings` (requires `wall_solids` and `door_positions`)
- [ ] Verify `floor_slabs`, `walls_with_openings`, and `room_boundaries` are present
- [ ] Publish complete model using `publish` when all required outputs are available

## Cautions
- Missing any prerequisite step (e.g., omitting `trace_rooms` before `build_floor_slabs`) invalidates the candidate
- Cannot parallelize critical dependencies like `resolve_door_positions` and `cut_openings`
- Floor slabs are a publication precondition - missing `floor_slabs` will prevent successful submission
- Ensure all calibration steps are completed before extrusion operations

Current observations and environment feedback always override this skill.
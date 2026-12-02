# Complete Model Assembly with Wall Network Preparation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model including room floors, walls, and scheduled door openings by following validated processing sequences and verifying all required outputs before submission.

## Possible Strategies
1. Prepare wall network topology using axis extraction and endpoint welding
2. Extrude walls to create full-height wall solids
3. Resolve door positions relative to wall solids
4. Cut openings in walls based on resolved door positions
5. Build room floor slabs using room boundaries
6. Verify all required outputs before final publication

## Retrieved Lessons
- **Wall network preparation** must precede floor slab construction and opening operations (from dependency-fp07-r02, dependency-fp07-r16)
- **Door position resolution** requires wall solids as foundational input (from dependency-fp07-r04, dependency-fp07-r17)
- **Cut openings** must execute before publication to create walls_with_openings (from dependency-fp07-r09)
- **Sequential processing** requires: extrude_walls → wall-network-preparation → build_floor_slabs → resolve_door_positions → cut_openings (from dependency-fp07-r10)
- **Final publication** requires floor_slabs, walls_with_openings, and assembled_plan (from dependency-fp07-r09, dependency-fp07-r16)

## Execution Checklist
- [ ] Confirm `assembled_plan` is available from source_sheets (starting_stock)
- [ ] Execute `extract_wall_axes` to create wall_axes
- [ ] Run `split_intersections` to generate split_axes
- [ ] Use `weld_endpoints` to form wall_network
- [ ] Run `extrude_walls` to produce wall_solids
- [ ] Verify `wall_solids` is in inventory
- [ ] Execute `resolve_door_positions` to create door_positions
- [ ] Confirm `door_positions` is available
- [ ] Apply `cut_openings` to generate walls_with_openings
- [ ] Check walls_with_openings is in inventory
- [ ] Run `trace_rooms` to establish room_boundaries
- [ ] Execute `build_floor_slabs` to create floor_slabs
- [ ] Verify floor_slabs is available
- [ ] Use `inspect` to confirm all required outputs (floor_slabs, walls_with_openings, assembled_plan) are present
- [ ] Execute `publish` to finalize complete_model

## Cautions
- Processing order is critical: repeating steps or missing prerequisites voids the candidate
- Must verify all required outputs are in inventory before using publish
- Wall network preparation must complete before opening operations
- Calibration steps require proper fragment registration
- Work unit consumption must be tracked to avoid exceeding resource limits (12 available)
- Cannot omit floor slab construction as it's required for complete_model
- Ensure door_positions is resolved before cutting openings
- Submission tool (publish) only available when all artifacts are confirmed
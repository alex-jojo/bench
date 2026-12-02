# Build Floor Slabs from Wall Network

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for all enclosed rooms using an existing wall network and room boundaries.

## Possible Strategies
1. Confirm wall_network exists (already in starting stock)
2. Trace rooms to create room_boundaries
3. Build floor slabs using room_boundaries
4. Verify completion and submit deliverable

## Retrieved Lessons
- **dependency-fp11-r13**: Requires sequential wall network formation (`weld_endpoints`) and room boundary extraction (`trace_rooms`) before floor slab construction
- **dependency-fp11-r07**: Floor slabs depend on assembled plan elements and calibration outputs already present in starting stock
- **dependency-fp11-r14**: Room boundaries must precede floor slab construction in the workflow

## Execution Checklist
- [ ] Confirm wall_network is available in inventory (already present)
- [ ] Execute `trace_rooms` to generate room_boundaries from wall_network and assembled_plan
- [ ] Use `build_floor_slabs` with room_boundaries as input to create floor_slabs
- [ ] Inspect inventory to verify floor_slabs is present
- [ ] Use `publish` to submit deliverable when all requirements are met

## Cautions
- Missing wall_network or room_boundaries will block floor slab creation
- Ensure sufficient work units (12 available) for processing
- Verify all required outputs are in inventory before submission
- Do not repeat completed operations like weld_endpoints or trace_rooms

Current observations and environment feedback always override this skill.
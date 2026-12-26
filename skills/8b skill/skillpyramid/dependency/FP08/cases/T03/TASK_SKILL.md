# Floor Slab Construction Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for all enclosed rooms using pre-existing wall network data and room boundaries.

## Possible Strategies
1. Verify room boundaries are defined using `trace_rooms` if missing
2. Construct floor slabs using `build_floor_slabs` with wall network data
3. Finalize with `publish` once floor slabs are confirmed

## Retrieved Lessons
- **Wall Network Dependency**: Requires complete `wall_network` from starting stock (already available)
- **Room Boundary Requirement**: Must trace rooms (`trace_rooms`) to define `room_boundaries` before slab construction
- **Sequential Construction**: Wall network → room boundaries → floor slabs (as per dependency-fp08-r13)

## Execution Checklist
- [ ] **Inspect Inventory**: Confirm `wall_network` is present (from starting stock)
- [ ] **Check Room Boundaries**: If `room_boundaries` missing, execute `trace_rooms`
- [ ] **Build Floor Slabs**: Run `build_floor_slabs` using wall network data
- [ ] **Verify Completion**: Confirm `floor_slabs` is in inventory
- [ ] **Publish Deliverable**: Use `publish` when all required outputs (`floor_slabs`, `assembled_plan`, `metric_mosaic`) are available

## Cautions
- Assumes `wall_network` is complete (already in starting stock)
- Requires `room_boundaries` for accurate slab placement; trace rooms if missing
- Do not omit `trace_rooms` - floor slabs depend on room boundaries for alignment
- Ensure all required outputs are present before using `publish`

Current observations and environment feedback always override this skill.
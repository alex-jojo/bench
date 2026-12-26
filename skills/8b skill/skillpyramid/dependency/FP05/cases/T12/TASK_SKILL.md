# Complete Floor-Wall Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model with floors, walls, and door openings using pre-existing structural data and sequential processing.

## Possible Strategies
1. Construct wall network from existing footprints and axes
2. Extrude walls into full-height solids
3. Resolve door positions using network geometry
4. Cut openings in walls based on door positions
5. Trace room boundaries for floor slab alignment
6. Build floor slabs within defined room spaces
7. Verify all components before final publication

## Retrieved Lessons
- **Wall Network Dependency**: Door positioning requires a fully constructed wall network (dependency-fp05-r11)
- **Sequential Processing**: Wall preparation must follow this order: footprints → extrusion → network → openings (dependency-fp05-r16)
- **Component Reuse**: Avoid redundant operations by leveraging existing outputs like assembled_plan and split_axes (dependency-fp05-r06)
- **Publication Requirements**: Final publish action depends on presence of walls_with_openings and floor_slabs (dependency-fp05-r09)

## Execution Checklist
- [ ] Confirm `wall_network` exists (required for door positioning)
- [ ] Verify `wall_solids` are available (prerequisite for cutting openings)
- [ ] Check `room_boundaries` are defined (needed for floor slab placement)
- [ ] Ensure `door_positions` are resolved (critical for opening creation)
- [ ] Execute `build_floor_slabs` using room boundaries
- [ ] Final verify all required outputs: `walls_with_openings`, `floor_slabs`, `room_boundaries`
- [ ] Call `publish` only when complete_model components are confirmed

## Cautions
- Do not attempt door positioning without a valid wall network
- Wall extrusion must complete before any opening operations
- Floor slabs require defined room boundaries
- Avoid repeating completed steps (e.g., cannot re-extrude walls)
- Publish action fails if any component is missing

Current observations and environment feedback always override this skill.
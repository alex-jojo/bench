# Floor Slab Construction with Wall Network

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct floor slabs for all enclosed rooms by establishing a validated wall network, tracing room boundaries, and building slabs based on resolved structural geometry.

## Possible Strategies
1. Assemble drawing fragments into a unified plan
2. Calibrate east and west sheets for metric alignment
3. Construct wall network from axes and intersections
4. Build wall footprints as structural foundation
5. Trace room boundaries from wall network
6. Generate floor slabs using room boundaries and wall footprints

## Retrieved Lessons
- **Wall Network Dependency**: Requires complete wall network before slab construction (dependency-fp05-r18)
- **Sequential Construction**: Wall footprints must precede room tracing (dependency-fp05-r07)
- **Fragment Calibration**: East/west metric calibration is prerequisite for assembled plan (dependency-fp05-r02)
- **Resource Management**: Must preserve work units for critical operations (dependency-fp05-r13)

## Execution Checklist
- [ ] Confirm `assembled_plan` is available from starting stock
- [ ] Execute `calibrate_east_sheet` and `calibrate_west_sheet` for metric alignment
- [ ] Run `stitch_sheets` to create `assembled_plan`
- [ ] [reuse skill: construct-wall-network] to generate `wall_network`
- [ ] Use `build_wall_footprints` with `assembled_plan` and `wall_network`
- [ ] Run `trace_rooms` to identify `room_boundaries`
- [ ] Execute `build_floor_slabs` with `room_boundaries` and `wall_footprints`
- [ ] Verify `floor_slabs` is in inventory before using `publish`

## Cautions
- Cannot reuse completed steps like `split_intersections` or `weld_endpoints` after wall network construction
- Requires `assembled_plan` as prerequisite; fails if missing
- Resource limits may restrict parallel operations - prioritize critical path
- Publication only allowed when `floor_slabs` is present in inventory

Current observations and environment feedback always override this skill.
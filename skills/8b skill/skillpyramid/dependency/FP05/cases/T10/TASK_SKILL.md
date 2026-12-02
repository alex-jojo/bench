# Door Position Resolution Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the `door_positions` output by sequentially processing wall footprints, extruding walls, cutting openings, and resolving door positions using required intermediate outputs.

## Possible Strategies
1. **Sheet Assembly**: Stitch fragmented drawings into an assembled plan
2. **Wall Network Formation**: Extract and split wall axes to create a coherent network
3. **Wall Construction**: Build footprints and extrude walls to create solids
4. **Opening Processing**: Cut scheduled openings in wall solids
5. **Door Position Resolution**: Locate openings in model coordinates

## Retrieved Lessons
- **Wall Network Dependency**: `resolve_door_positions` requires a complete wall network (dependency-fp05-r01)
- **Sequential Processing**: Wall extrusion and opening cuts must precede door position resolution (dependency-fp05-r05)
- **Complete Model Requirements**: Floor slabs and wall extrusion are mandatory even for door position deliverables (dependency-fp05-r19)

## Execution Checklist
- [ ] Confirm `assembled_plan` exists (from `stitch_sheets`)
- [ ] Extract wall axes using `extract_wall_axes`
- [ ] Split intersections with `split_intersections`
- [ ] Weld endpoints to form `wall_network`
- [ ] Build wall footprints via `build_wall_footprints`
- [ ] Extrude walls to create `wall_solids`
- [ ] Cut openings in walls using `cut_openings`
- [ ] Resolve door positions with `resolve_door_positions`
- [ ] Verify all required outputs (`door_positions`, `walls_with_openings`, `wall_network`) are present
- [ ] Use `publish` to export deliverable when all dependencies are satisfied

## Cautions
- Missing any prior step (e.g., no `wall_network`) will prevent `resolve_door_positions` from executing
- Starting_stock contains `source_sheets` but not intermediate outputs - all processing must be explicitly called
- Publication requires all artifacts (`floor_slabs`, `walls_with_openings`, `room_boundaries`) even if not directly requested

Current observations and environment feedback always override this skill.


```markdown
# Skill: Complete Model Assembly via Sequential Processing

## Application Procedure
1. **Inspect Inventory**: Use `inspect` to confirm starting_stock includes `assembled_plan`, `metric_mosaic`, `source_sheets`, `wall_axes`, and `split_axes`.
2. **Form Wall Network**: Execute `split_intersections` → `weld_endpoints` to create `wall_network` (required for wall extrusion and floor slabs).
3. **Trace Rooms**: Run `trace_rooms` to generate `room_boundaries` (prerequisite for `build_floor_slabs`).
4. **Build Floor Slabs**: Use `build_floor_slabs` with `room_boundaries` to produce `floor_slabs` (mandatory for submission).
5. **Extrude Walls**: Apply `extrude_walls` to `wall_footprints` (derived from `wall_network`) to generate `wall_solids`.
6. **Resolve Door Positions**: Call `resolve_door_positions` to locate openings in model coordinates (`door_positions`).
7. **Cut Openings**: Use `cut_openings` with `wall_solids` and `door_positions` to create `walls_with_openings`.
8. **Publish**: Submit via `publish` only when all deliverables (`floor_slabs`, `walls_with_openings`, `assembled_plan`) are confirmed in inventory.

## Conditional Rules
- **Mandatory Floor Slabs**: `build_floor_slabs` must precede `publish` (R04, R15). Missing `floor_slabs` voids submission.
- **Wall Extrusion Before Openings**: `extrude_walls` must complete before `cut_openings` (R08, R09, R18, R20). `wall_solids` is prerequisite for openings.
- **Door Position Dependency**: `resolve_door_positions` must succeed before `cut_openings` (R07, R13, R16, R17). `door_positions` is required for openings.
- **Wall Network Formation**: `split_intersections` and `weld_endpoints` are required to derive `wall_network` (R01, R03, R10, R14). Skipping these invalidates later steps.
- **Room Boundaries**: `trace_rooms` must complete before `build_floor_slabs` (R03, R11, R14, R15). Missing `room_boundaries` blocks floor slab creation.

## Unresolved Cases
- **Alternative Floor Slab Paths**: Could `floor_slabs` be generated without `trace_rooms`? No evidence supports this; R15 confirms failure without `room_boundaries`.
- **Wall Footprints Redundancy**: Is `build_wall_footprints` always required? Trajectory R18 omits it, but R05/R12 suggest it may be necessary if `wall_solids` are not pre-existing.
- **Door Position Independence**: Could `door_positions` be resolved without `extrude_walls`? R13 rules this out, as `wall_solids` is a direct input to `resolve_door_positions`.
- **Tool Variability**: Are there unlisted tools for `walls_with_openings`? Public tool definitions explicitly assign `cut_openings` as the sole producer (R02, R16).

## Citation
- **Trajectory R04**: Publication rejection due to missing `floor_slabs`.
- **Trajectory R18**: Valid sequence of `extrude_walls` → `resolve_door_positions` → `cut_openings` for `walls_with_openings`.
- **Trajectory R15**: Confirms `build_floor_slabs` requires `trace_rooms` and `extrude_walls`.
- **Trajectory R07**: Directly links missing `resolve_door_positions` to publication rejection.
```
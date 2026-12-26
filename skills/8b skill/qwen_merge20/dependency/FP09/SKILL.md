

```markdown
# Floor Plan Construction Skill (FP09)

## Application Procedure
1. **Calibrate Fragments**: Execute `calibrate_east_sheet` and `calibrate_west_sheet` to produce `east_metric` and `west_metric`.
2. **Stitch Sheets**: Use `stitch_sheets` with `east_metric` and `west_metric` to generate `assembled_plan`.
3. **Extract Wall Axes**: Run `extract_wall_axes` to produce `wall_axes`.
4. **Split Intersections**: Use `split_intersections` on `wall_axes` to create `split_axes`.
5. **Weld Endpoints**: Execute `weld_endpoints` on `split_axes` to form `wall_network`.
6. **Resolve Door Positions**: Apply `resolve_door_positions` using `wall_network` to generate `door_positions`.
7. **Build Wall Footprints**: Run `build_wall_footprints` to produce `wall_footprints`.
8. **Extrude Walls**: Use `extrude_walls` on `wall_footprints` to create `wall_solids`.
9. **Cut Openings**: Execute `cut_openings` with `wall_solids` and `door_positions` to generate `walls_with_openings`.
10. **Trace Rooms**: Run `trace_rooms` to produce `room_boundaries`.
11. **Build Floor Slabs**: Use `build_floor_slabs` with `room_boundaries` to create `floor_slabs`.
12. **Publish**: Call `publish` only when all required outputs (`floor_slabs`, `walls_with_openings`, `assembled_plan`, `wall_network`, `door_positions`) are present.

## Conditional Rules
- **Calibration Prerequisite**: `assembled_plan` requires both `east_metric` and `west_metric` from calibration steps.
- **Wall Network Dependency**: `resolve_door_positions` and `build_floor_slabs` depend on `wall_network` (derived from `split_axes` and `weld_endpoints`).
- **Extrusion Before Openings**: `cut_openings` requires `wall_solids` (produced by `extrude_walls`) and `door_positions`.
- **Room Boundaries Requirement**: `build_floor_slabs` necessitates `room_boundaries` from `trace_rooms`.
- **Publication Validity**: `publish` is valid only when all deliverables (`floor_slabs`, `walls_with_openings`, `assembled_plan`) are in inventory.
- **Tool Reuse**: Reuse outputs like `wall_network` and `door_positions` across steps to avoid redundant processing.

## Unresolved Cases
- **Alternative Ordering**: Could `trace_rooms` precede `split_intersections`? Evidence from R01 and R11 rules this out; `split_intersections` must occur before `weld_endpoints` for `wall_network`.
- **Calibration Necessity**: Is `calibrate_mosaic` required for publication? R03 and R19 show rejection without `floor_slabs`, but `calibrate_mosaic` is untested in this instance.
- **Floor Slabs Dependency**: Could `floor_slabs` be derived from `wall_solids` instead of `room_boundaries`? R03 and R20 confirm `room_boundaries` are explicitly required in this workflow.
- **Door Position Alternatives**: Could `door_positions` be inferred from `wall_solids` without `resolve_door_positions`? R07 and R15 confirm this tool is the sole producer of `door_positions`.

## Notes
- This skill applies to work orders requiring `floor_slabs` and `walls_with_openings` as deliverables, with starting_stock including `assembled_plan` and calibrated fragments.
- Single-instance evidence (e.g., FP09) does not establish universal rules; this skill is context-specific to the observed trajectory.
- Failed submissions (e.g., R03, R17) confirm missing steps directly correlate with publication rejection, but do not generalize to all scenarios.
```
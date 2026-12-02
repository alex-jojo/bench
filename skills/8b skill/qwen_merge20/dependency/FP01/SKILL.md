

```markdown
# Floor-Plan Completion Skill (FP01)

## Application Procedure
1. **Calibrate Fragments**: Execute `calibrate_east_sheet` and `calibrate_west_sheet` to produce `east_metric` and `west_metric`.  
2. **Assemble Plan**: Use `stitch_sheets` to create `assembled_plan` (required for wall alignment).  
3. **Extract Wall Axes**: Run `extract_wall_axes` to generate `wall_axes`.  
4. **Split Intersections**: Apply `split_intersections` to produce `split_axes`.  
5. **Weld Endpoints**: Use `weld_endpoints` to form `wall_network` (critical for wall extrusion).  
6. **Build Wall Footprints**: Execute `build_wall_footprints` to generate `wall_footprints`.  
7. **Extrude Walls**: Run `extrude_walls` to create `wall_solids` (required for openings).  
8. **Resolve Door Positions**: Use `resolve_door_positions` to produce `door_positions` (depends on `wall_solids`).  
9. **Cut Openings**: Apply `cut_openings` to generate `walls_with_openings` (requires `door_positions` and `wall_solids`).  
10. **Trace Rooms**: Run `trace_rooms` to generate `room_boundaries` (required for floor slabs).  
11. **Build Floor Slabs**: Execute `build_floor_slabs` to produce `floor_slabs` (depends on `room_boundaries` and `wall_network`).  
12. **Publish**: Use `publish` only after confirming all deliverables (`floor_slabs`, `walls_with_openings`, `room_boundaries`) are in inventory.  

## Conditional Rules
- **Calibration Dependency**: `stitch_sheets` must precede `extract_wall_axes` if `assembled_plan` is not pre-existing.  
- **Wall Network Requirement**: `weld_endpoints` is mandatory for `trace_rooms` and `build_floor_slabs`.  
- **Door Position Sequence**: `resolve_door_positions` must occur after `extrude_walls` (to ensure `wall_solids` exists).  
- **Floor Slab Precondition**: `build_floor_slabs` requires both `room_boundaries` (from `trace_rooms`) and `wall_network` (from `weld_endpoints`).  
- **Publication Validation**: `publish` is only valid if `floor_slabs` and `walls_with_openings` are present (no exceptions in FP01).  

## Unresolved Cases
- **Alternative Path for Openings**: If `wall_solids` are pre-existing, could `cut_openings` skip `extrude_walls`? **Unconfirmed** (no evidence in FP01).  
- **Room Boundary Derivation**: Could `room_boundaries` be inferred from `assembled_plan` instead of `trace_rooms`? **Evidence Rules Out** (FP01 requires explicit `trace_rooms`).  
- **Calibration Redundancy**: Is `stitch_sheets` necessary if `assembled_plan` is already in `starting_stock`? **Unresolved** (FP01 includes `assembled_plan` but uses `stitch_sheets`).  
- **Door Position Independence**: Could `resolve_door_positions` operate on `wall_network` without `wall_solids`? **Evidence Rules Out** (FP01 requires `wall_solids` for door placement).  

## Reservations
- **Tool Order Ambiguity**: Some sources suggest `build_wall_footprints` could be omitted if `wall_solids` are pre-existing, but FP01 requires it.  
- **Floor Slab Exclusion**: If deliverables exclude floors, `build_floor_slabs` may be optional. **Context-Specific** (FP01 explicitly requires it).  
- **Metric Mosaic Role**: `calibrate_mosaic` is not used in FP01, but its necessity for other instances remains unclear.  

## Citation
This skill is derived from successful trajectories (R01–R20) under FP01’s constraints. Conflicts are resolved by prioritizing evidence from trajectories where steps were executed and validated. Unresolved cases reflect gaps in testing or conflicting assumptions across sources.
```
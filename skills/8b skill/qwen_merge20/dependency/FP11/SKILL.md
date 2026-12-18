

```markdown
# Floor Plan Construction Skill (FP11)

## Application Procedure
1. **Calibrate Fragments**: Execute `calibrate_east_sheet` and `calibrate_west_sheet` to produce `east_metric` and `west_metric`.  
2. **Stitch Sheets**: Use `stitch_sheets` to create `assembled_plan`.  
3. **Extract Wall Axes**: Run `extract_wall_axes` to generate `wall_axes`.  
4. **Split Intersections**: Use `split_intersections` to produce `split_axes`.  
5. **Weld Endpoints**: Execute `weld_endpoints` to form `wall_network`.  
6. **Trace Rooms**: Run `trace_rooms` to generate `room_boundaries`.  
7. **Build Floor Slabs**: Use `build_floor_slabs` to create `floor_slabs` (requires `room_boundaries`).  
8. **Build Wall Footprints**: Execute `build_wall_footprints` to produce `wall_footprints`.  
9. **Extrude Walls**: Run `extrude_walls` to generate `wall_solids`.  
10. **Resolve Door Positions**: Use `resolve_door_positions` to create `door_positions` (requires `wall_network` and `room_boundaries`).  
11. **Cut Openings**: Execute `cut_openings` to produce `walls_with_openings` (requires `wall_solids` and `door_positions`).  
12. **Publish**: Use `publish` only when all deliverables (`floor_slabs`, `walls_with_openings`, `assembled_plan`) are confirmed in inventory.

## Conditional Rules
- **Floor Slabs Dependency**: `build_floor_slabs` requires `room_boundaries` (generated via `trace_rooms` after `weld_endpoints`, `split_intersections`, and `extract_wall_axes`).  
- **Wall Openings Dependency**: `cut_openings` requires `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`).  
- **Door Positions Dependency**: `resolve_door_positions` requires `wall_network` (from `weld_endpoints`) and `room_boundaries` (from `trace_rooms`).  
- **Publication Precondition**: `publish` is only valid if `floor_slabs`, `walls_with_openings`, and `assembled_plan` are present in `available_outputs`.  

## Unresolved Cases
- **Alternative Path for Door Positions**: Could `door_positions` be derived from `assembled_plan` without explicit `resolve_door_positions`?  
  - **Uncertain**: Trajectory R06 shows `door_positions` was missing at publication, but no evidence confirms or denies alternative derivation methods.  
- **Extrusion Bypass**: Could `walls_with_openings` be generated without `extrude_walls` if `wall_network` is used directly?  
  - **Ruled Out**: R04 and R08 confirm `wall_solids` (from `extrude_walls`) is a prerequisite for `cut_openings`.  
- **Room Boundaries Alternative**: Could `floor_slabs` be built without `trace_rooms` if `room_boundaries` are pre-existing?  
  - **Untested**: R01 and R20 show `room_boundaries` must be generated via `trace_rooms` when not in starting_stock.  

## Evidence-Based Exclusions
- **Missing Floor Slabs**: R02 and R07 confirm `publish` fails without `floor_slabs`, proving `build_floor_slabs` is mandatory.  
- **Missing Wall Openings**: R04, R08, and R17 validate that `extrude_walls` → `resolve_door_positions` → `cut_openings` is required for `walls_with_openings`.  
- **Sequential Dependencies**: R11 and R12 show `cut_openings` must precede `resolve_door_positions` (contrary to some sources), but this is context-specific and untested in other cases.  

## Caveats
- This skill applies to FP11's starting_stock (includes `east_metric`, `west_metric`, `assembled_plan`, `split_axes`, `wall_axes`).  
- Tool order and inventory composition may vary in other instances; this skill is tailored to the observed conditions.  
- Reordering steps (e.g., skipping `trace_rooms`) voids the workflow, as seen in failed trajectories.  
```
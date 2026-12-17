

# Floor Plan Model Construction Skill

## Application Procedure
1. **Calibrate Fragments**: Execute `calibrate_east_sheet` and `calibrate_west_sheet` to produce `east_metric` and `west_metric`.  
2. **Stitch Sheets**: Use `stitch_sheets` to generate `assembled_plan`.  
3. **Extract Wall Axes**: Run `extract_wall_axes` to create `wall_axes`.  
4. **Split Intersections**: Use `split_intersections` to produce `split_axes`.  
5. **Weld Endpoints**: Execute `weld_endpoints` to generate `wall_network`.  
6. **Trace Rooms**: Run `trace_rooms` to create `room_boundaries`.  
7. **Build Floor Slabs**: Use `build_floor_slabs` requiring `room_boundaries` from step 6.  
8. **Build Wall Footprints**: Execute `build_wall_footprints` to generate `wall_footprints`.  
9. **Extrude Walls**: Use `extrude_walls` to produce `wall_solids`.  
10. **Resolve Door Positions**: Run `resolve_door_positions` requiring `wall_network` (step 5) and `room_boundaries` (step 6).  
11. **Cut Openings**: Use `cut_openings` requiring `wall_solids` (step 9) and `door_positions` (step 10).  
12. **Publish**: Execute `publish` only if all deliverables (`floor_slabs`, `walls_with_openings`, `assembled_plan`) are confirmed in `available_outputs`.

---

## Conditional Rules
- **Calibration Requirement**:  
  - `calibrate_east_sheet` and `calibrate_west_sheet` must precede `stitch_sheets` to produce `assembled_plan`.  
  - If `assembled_plan` is already in `starting_stock`, skip calibration steps.  

- **Wall Network Dependency**:  
  - `weld_endpoints` must complete before `trace_rooms` to generate `room_boundaries`.  
  - `wall_network` is required for both `trace_rooms` and `resolve_door_positions`.  

- **Floor Slab Prerequisite**:  
  - `build_floor_slabs` requires `room_boundaries` (produced by `trace_rooms`).  
  - If `room_boundaries` exist in `starting_stock`, skip `trace_rooms`.  

- **Openings Workflow**:  
  - `extrude_walls` must precede `cut_openings` to generate `wall_solids`.  
  - `resolve_door_positions` must complete before `cut_openings` to define opening locations.  

- **Publication Condition**:  
  - `publish` is only valid if `floor_slabs`, `walls_with_openings`, and `assembled_plan` are in `available_outputs`.  

---

## Unresolved Cases
1. **Alternative Calibration Path**:  
   - Could `calibrate_mosaic` replace fragment calibration if `assembled_plan` is already aligned?  
   - **Uncertain**: Trajectories do not test this, but `calibrate_mosaic` is not used in validated workflows.  

2. **Room Boundary Skipping**:  
   - If `room_boundaries` are pre-existing in `starting_stock`, is `trace_rooms` optional?  
   - **Evidence Rules Out**: R01 and R20 confirm `room_boundaries` are generated via `trace_rooms` when not in `starting_stock`.  

3. **Door Position Independence**:  
   - Could `resolve_door_positions` bypass `wall_network` if door placements are pre-defined?  
   - **Uncertain**: R11 and R15 show `resolve_door_positions` depends on `wall_network` for coordinates.  

4. **Tool Redundancy**:  
   - Is `build_wall_footprints` redundant if `wall_network` is already available?  
   - **Evidence Rules Out**: R10 and R16 confirm `build_wall_footprints` is required to generate `wall_solids` for openings.  

---

## Exceptions and Precedence
- **Irreversible Failures**:  
  - If a step fails (e.g., missing `wall_solids`), the workflow must restart from the last confirmed inventory.  
  - Reusing unprocessed outputs (e.g., `assembled_plan` directly) voids the candidate.  

- **Tool Order Conflicts**:  
  - `resolve_door_positions` must precede `cut_openings` (R11) but may follow `extrude_walls` (R10).  
  - Conflicts are resolved by checking inventory availability at execution time.  

- **Starting Stock Overrides**:  
  - If `wall_solids` or `room_boundaries` exist in `starting_stock`, skip prior steps (e.g., `extrude_walls` or `trace_rooms`).  

---

## Final Notes
This skill applies to work orders requiring `complete_model` deliverables with floor slabs, wall openings, and door positions. It assumes `starting_stock` includes `east_metric`, `west_metric`, and `assembled_plan`. Variations in inventory or deliverables may require adjustments to the sequence.
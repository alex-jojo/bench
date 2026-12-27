

```markdown
# Skill: Floor-Plan Model Construction and Delivery

## Application Procedure
1. **Calibrate Fragments**: Use `calibrate_east_sheet` and `calibrate_west_sheet` to prepare fragments for assembly.  
2. **Stitch Sheets**: Execute `stitch_sheets` to create an `assembled_plan` for integration.  
3. **Extract and Split Axes**: Run `extract_wall_axes` and `split_intersections` to define wall intersections.  
4. **Weld Endpoints**: Use `weld_endpoints` to connect wall axes into a `wall_network`.  
5. **Trace Rooms**: Apply `trace_rooms` to identify `room_boundaries`.  
6. **Resolve Door Positions**: Execute `resolve_door_positions` to locate door openings in model coordinates.  
7. **Build Floor Slabs**: If required, use `build_floor_slabs` to generate `floor_slabs` from `room_boundaries`.  
8. **Extrude Walls**: If needed, run `extrude_walls` to create `wall_solids` for structural walls.  
9. **Cut Openings**: If required, execute `cut_openings` to produce `walls_with_openings` from `wall_solids` and `door_positions`.  
10. **Publish**: Use `publish` only when all deliverables (e.g., `floor_slabs`, `walls_with_openings`, `complete_model`) are confirmed in `available_outputs`.  

## Conditional Rules
- **Floor Slabs Requirement**:  
  - If the deliverable is `floor_slabs`, ensure `build_floor_slabs` is executed after `trace_rooms` and `weld_endpoints`.  
  - If `build_floor_slabs` is skipped, the final `publish` will fail unless `floor_slabs` is pre-existing in `starting_stock`.  

- **Door Positions Requirement**:  
  - If the deliverable requires `door_positions`, `resolve_door_positions` must be executed after `trace_rooms`, `split_intersections`, and `weld_endpoints`.  
  - Skipping `resolve_door_positions` voids the candidate and rejects `publish`.  

- **Walls with Openings Requirement**:  
  - If the deliverable is `walls_with_openings`, execute `cut_openings` after `extrude_walls` and `resolve_door_positions`.  
  - Skipping `cut_openings` results in a failed `publish` due to missing `walls_with_openings`.  

- **Complete Model Requirement**:  
  - For `complete_model`, ensure `build_floor_slabs`, `extrude_walls`, `resolve_door_positions`, and `cut_openings` are all executed.  
  - Missing any of these steps voids the candidate and rejects `publish`.  

- **Single-Use Processing**:  
  - Repeating or skipping required steps (e.g., `build_floor_slabs`, `cut_openings`) voids the candidate and ends the order.  
  - Reuse starting_stock outputs (e.g., `assembled_plan`, `wall_axes`) to avoid redundant processing.  

## Unresolved Cases
- **Alternative Path for Door Positions**:  
  - Could `door_positions` be derived from `room_boundaries` without `resolve_door_positions`? The trajectory in R03 explicitly uses `resolve_door_positions`, but this untested possibility remains unresolved.  

- **Alternative for Walls with Openings**:  
  - Could `walls_with_openings` be generated without `cut_openings` (e.g., via `wall_solids` or `wall_axes`)? The trajectory in R05 confirms `cut_openings` is mandatory, but this is untested in other scenarios.  

- **Ordering Flexibility**:  
  - The rules allow reordering independent operations (e.g., `split_intersections` before `weld_endpoints`), but the required sequence for deliverables (e.g., `extrude_walls` → `resolve_door_positions` → `cut_openings`) is critical.  

- **Calibrate Mosaic Dependency**:  
  - The role of `calibrate_mosaic` in producing `metric_mosaic` is untested. While it is not required for `floor_slabs` or `walls_with_openings`, its inclusion might be necessary for other deliverables not specified in the sources.  

## Key Dependencies
- `build_floor_slabs` requires `room_boundaries` (from `trace_rooms`) and `wall_network` (from `weld_endpoints`).  
- `walls_with_openings` depends on `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`).  
- `complete_model` requires all outputs: `floor_slabs`, `walls_with_openings`, `door_positions`, and `assembled_plan`.  

## Notes
- **Failed Submissions**: A rejected `publish` indicates missing artifacts for the observed deliverable (e.g., `floor_slabs`, `walls_with_openings`). These failures are evidence against the trajectory’s validity for that case.  
- **Process Score**: A score of 1.0 (as in R01, R10, R18) confirms all required steps were completed without failure.  
- **Inventory Reuse**: Starting_stock outputs (e.g., `assembled_plan`, `east_metric`, `west_metric`) must be reused to avoid redundant processing.  

This skill synthesizes the critical steps, dependencies, and rules from the sources, ensuring compliance with the task’s constraints and deliverables.
```
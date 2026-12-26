

```markdown
# Floor-Plan Construction Skill for FP11

## Application Procedure
1. **Calibrate Fragments**: Execute `calibrate_west_sheet` and `calibrate_east_sheet` to produce `west_metric` and `east_metric`.  
2. **Stitch Sheets**: Use `stitch_sheets` with `west_metric` and `east_metric` to generate `assembled_plan`.  
3. **Extract Wall Axes**: Run `extract_wall_axes` on `assembled_plan` to produce `wall_axes`.  
4. **Split Intersections**: Apply `split_intersections` to `wall_axes` for `split_axes`.  
5. **Weld Endpoints**: Use `weld_endpoints` on `split_axes` to create `wall_network`.  
6. **Trace Rooms**: Execute `trace_rooms` on `wall_network` to generate `room_boundaries`.  
7. **Build Floor Slabs**: Run `build_floor_slabs` using `room_boundaries` to produce `floor_slabs`.  
8. **Resolve Door Positions**: Use `resolve_door_positions` on `wall_network` and `room_boundaries` to generate `door_positions`.  
9. **Extrude Walls**: Apply `extrude_walls` to `wall_network` to create `wall_solids`.  
10. **Cut Openings**: Execute `cut_openings` with `wall_solids` and `door_positions` to produce `walls_with_openings`.  
11. **Publish**: Use `publish` only if all outputs (`floor_slabs`, `walls_with_openings`, `assembled_plan`) are confirmed in inventory.

## Conditional Rules
- **Calibration Dependency**: `stitch_sheets` requires both `west_metric` and `east_metric` (from steps 1).  
- **Wall Network Prerequisite**: `trace_rooms` and `resolve_door_positions` depend on `wall_network` (step 5).  
- **Floor Slabs Dependency**: `build_floor_slabs` requires `room_boundaries` (step 6).  
- **Openings Dependency**: `cut_openings` needs `wall_solids` (step 9) and `door_positions` (step 8).  
- **Publish Validation**: `publish` is valid only if `floor_slabs` and `walls_with_openings` are present (steps 7 and 10).  

## Unresolved Cases
1. **Alternative Paths**:  
   - Could `calibrate_mosaic` replace `stitch_sheets`? No, as `assembled_plan` is explicitly required for `trace_rooms`.  
   - Could `resolve_door_positions` bypass `trace_rooms`? Evidence rules this out; `room_boundaries` is a prerequisite.  
2. **Missing Dependencies**:  
   - If `wall_solids` are absent, `cut_openings` fails. This trajectory assumes `extrude_walls` is always required.  
   - If `floor_slabs` are missing, `publish` fails. This is confirmed by trajectory R07.  
3. **Order Ambiguity**:  
   - Is `build_wall_footprints` required for `walls_with_openings`? Trajectory R08 rules this out; `extrude_walls` is critical.  
   - Could `resolve_door_positions` precede `extrude_walls`? Trajectory R04 rules this out; `wall_solids` are required for openings.  

## Evidence-Based Constraints
- **Critical Steps**:  
  - `build_floor_slabs` is mandatory for `floor_slabs` (R07).  
  - `cut_openings` requires `wall_solids` (R04).  
- **Inventory Validation**:  
  - All steps depend on prior outputs. Repeating or skipping steps voids the workflow.  
- **Submission Rejection**:  
  - Failed submissions (e.g., R02) indicate missing outputs (e.g., `floor_slabs`) but do not invalidate prior steps.  

## Notes
- This skill assumes starting_stock includes `assembled_plan`, `wall_axes`, and calibrated fragments (`east_metric`, `west_metric`).  
- Generalizations to other workflows are not supported; this is instance-specific to FP11.  
- Conflicts between rules (e.g., `build_wall_footprints` vs. `extrude_walls`) are resolved by evidence from trajectories.  
```
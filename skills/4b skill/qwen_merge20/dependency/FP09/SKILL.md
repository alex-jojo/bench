

```markdown
# FP09 Skill: Floor-Plan Model Construction

## Application Procedure

1. **Calibrate Fragments**:  
   - Use `calibrate_east_sheet` to produce `east_metric`.  
   - If `west_metric` is in `starting_stock`, skip `calibrate_west_sheet`.  
   - If `west_metric` is not available, execute `calibrate_west_sheet` to produce `west_metric`.

2. **Stitch Sheets**:  
   - Use `stitch_sheets` to produce `assembled_plan` (required for `build_floor_slabs` and `trace_rooms`).

3. **Extract Wall Axes**:  
   - Use `extract_wall_axes` to produce `wall_axes` (required for `split_intersections`).

4. **Split Intersections**:  
   - Use `split_intersections` to produce `split_axes` (required for `weld_endpoints`).

5. **Weld Endpoints**:  
   - Use `weld_endpoints` to produce `wall_network` (required for `trace_rooms`).

6. **Trace Rooms**:  
   - Use `trace_rooms` to produce `room_boundaries` (required for `build_floor_slabs`).

7. **Build Floor Slabs**:  
   - Use `build_floor_slabs` to produce `floor_slabs` (requires `room_boundaries` and `assembled_plan`).

8. **Build Wall Footprints**:  
   - Use `build_wall_footprints` to produce `wall_footprints` (optional, not required for `publish`).

9. **Extrude Walls**:  
   - Use `extrude_walls` to produce `wall_solids` (required for `cut_openings`).

10. **Resolve Door Positions**:  
    - Use `resolve_door_positions` to produce `door_positions` (required for `cut_openings`).

11. **Cut Openings**:  
    - Use `cut_openings` to produce `walls_with_openings` (requires `wall_solids` and `door_positions`).

12. **Publish**:  
    - Use `publish` only when all required artifacts (`floor_slabs`, `walls_with_openings`, `assembled_plan`, `door_positions`, etc.) are confirmed in `available_outputs`.

---

## Conditional Rules

- **Calibrate Sheets**:  
  - If `west_metric` is in `starting_stock`, skip `calibrate_west_sheet`.  
  - If `west_metric` is missing, execute `calibrate_west_sheet`.

- **Build Floor Slabs**:  
  - Requires `room_boundaries` (from `trace_rooms`) and `assembled_plan` (from `stitch_sheets`).  
  - If either is missing, the step is voided.

- **Cut Openings**:  
  - Requires `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`).  
  - If either is missing, the step is voided.

- **Publish**:  
  - Only valid if all required artifacts (`floor_slabs`, `walls_with_openings`, `assembled_plan`, `door_positions`, `room_boundaries`, `wall_solids`) are confirmed in `available_outputs`.  
  - If any artifact is missing, `publish` is rejected.

---

## Resolved Cases

- **Door Positions**:  
  - Exclusively produced by `resolve_door_positions`.  
  - Required for `cut_openings` and `publish`.

- **Floor Slabs**:  
  - Exclusively produced by `build_floor_slabs`.  
  - Requires `room_boundaries` and `assembled_plan`.

- **Walls With Openings**:  
  - Exclusively produced by `cut_openings`.  
  - Requires `wall_solids` and `door_positions`.

- **Calibration**:  
  - `calibrate_east_sheet` is always required.  
  - `calibrate_west_sheet` is skipped if `west_metric` is in `starting_stock`.

---

## Unresolved Cases

- **Alternative Paths for Door Positions**:  
  - No evidence supports deriving `door_positions` from `wall_axes` or `split_axes` instead of `resolve_door_positions`.

- **Alternative Paths for Floor Slabs**:  
  - No evidence supports generating `floor_slabs` from `wall_solids` or `assembled_plan` instead of `build_floor_slabs`.

- **Calibrate Mosaic**:  
  - `calibrate_mosaic` is not required if `assembled_plan` is available from `starting_stock`, but its necessity for full calibration remains untested.

- **Split Axes vs. Weld Endpoints**:  
  - The role of `split_intersections` in wall network construction is not fully clarified in the trajectory.

---

## Key Constraints

- **Single-Use Processing**:  
  - No repeated operations (e.g., `split_intersections`) are allowed.  
  - Repeating completed processing voids the candidate.

- **Inventory Reuse**:  
  - All intermediate outputs (e.g., `split_axes`, `wall_network`) must be reused in subsequent steps.

- **Process Score**:  
  - A score of 1.0 indicates all required operations were completed without failure.  
  - A score of 0.0 indicates a voided candidate.

- **Publication Conditions**:  
  - `publish` is only valid when all required artifacts are confirmed in `available_outputs`.

---

## Notes

- **Failed Submissions**:  
  - A failed `publish` indicates missing artifacts, but does not void prior steps unless explicitly stated.

- **Unverified Steps**:  
  - The necessity of `calibrate_mosaic` for full drawing calibration is untested in this instance.

- **Order of Operations**:  
  - Steps must follow dependency chains (e.g., `weld_endpoints` before `trace_rooms`).

This skill ensures the correct sequence of operations to generate the required deliverables while respecting the constraints and dependencies outlined in the task rules.
```
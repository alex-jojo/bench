

```markdown
# FP02 Floor-Plan Model Assembly Skill

## Application Procedure

To deliver a complete floor-plan model (`complete_model`) with rooms, walls, and door openings, follow this sequence:

1. **Calibrate the assembled plan**  
   - Run `calibrate_mosaic` (produces `metric_mosaic`) to ensure metric consistency for the plan.

2. **Process wall axes and form wall network**  
   - Run `extract_wall_axes` (produces `wall_axes`) → `split_intersections` (produces `split_axes`) → `weld_endpoints` (produces `wall_network`).  
   - This sequence forms a connected wall network required for downstream operations.

3. **Generate door positions**  
   - Run `resolve_door_positions` (produces `door_positions`) **after** `wall_network` is confirmed.  
   - Door positions are prerequisites for cutting openings in walls.

4. **Construct walls with openings**  
   - Run `build_wall_footprints` (produces `wall_footprints`) → `extrude_walls` (produces `wall_solids`) → `cut_openings` (produces `walls_with_openings`).  
   - Ensure `door_positions` is available before `cut_openings`.

5. **Generate floor slabs**  
   - Run `trace_rooms` (produces `room_boundaries`) → `build_floor_slabs` (produces `floor_slabs`).  
   - Room boundaries must be derived from the wall network before slab construction.

6. **Publish the complete model**  
   - Use `publish` only when `floor_slabs` and `walls_with_openings` are confirmed in inventory.  
   - Submission fails if either artifact is missing.

---

## Conditional Rules

- **Prerequisites for `resolve_door_positions`**:  
  - Requires `wall_network` (from `weld_endpoints`) and `assembled_plan` (in `starting_stock`).  

- **Prerequisites for `cut_openings`**:  
  - Requires `wall_solids` (from `extrude_walls`) and `door_positions`.  

- **Prerequisites for `build_floor_slabs`**:  
  - Requires `room_boundaries` (from `trace_rooms`).  

- **Inventory checks**:  
  - Use `inspect` to confirm all required artifacts (`floor_slabs`, `walls_with_openings`, `room_boundaries`, `door_positions`) are present before `publish`.  

- **Starting_stock assumptions**:  
  - If `assembled_plan`, `wall_network`, or `split_axes` are in `starting_stock`, reuse them without reprocessing.  

- **Work unit constraints**:  
  - Avoid repeating operations (e.g., re-running `extrude_walls`) to prevent voiding the candidate.  

---

## Unresolved Cases

1. **Alternative calibration workflows**:  
   - Uncertain if `calibrate_east_sheet`/`calibrate_west_sheet` could substitute for `calibrate_mosaic` if `assembled_plan` fragments are uncalibrated.  

2. **Order flexibility**:  
   - Untested whether `trace_rooms` could precede `resolve_door_positions` if room boundaries are independent of door positions.  

3. **Dependency on `metric_mosaic`**:  
   - Unclear if `metric_mosaic` is strictly required for `complete_model` validation, as it was already in `starting_stock` in some trajectories.  

4. **Redundant steps**:  
   - No evidence confirms whether `split_intersections` is required if wall axes are non-intersecting.  

5. **Resource constraints**:  
   - Trajectories with zero work units may fail to execute critical steps (e.g., `build_floor_slabs`) even if prerequisites are met.  

6. **Alternative inputs for `build_floor_slabs`**:  
   - Uncertain if `room_boundaries` could be derived from `wall_footprints` instead of `trace_rooms`.  

---

## Trajectory-Specific Notes

- **Success in R01–R17**: The sequence `calibrate_mosaic → extract_wall_axes → split_intersections → weld_endpoints → resolve_door_positions` was validated for door positions.  
- **Failure in R02, R08, R16**: Missing `floor_slabs` caused `publish` to fail, confirming it is a mandatory deliverable.  
- **Failure in R10, R19**: Skipping `cut_openings` or `build_floor_slabs` voided the candidate, emphasizing their irreplaceability.  

This skill assumes `starting_stock` includes `assembled_plan`, `wall_network`, and `split_axes`. Adjustments may be needed for cases requiring fragment calibration or alternative input geometries.
```
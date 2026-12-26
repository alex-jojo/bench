

```markdown
# Skill: Construct Floor-Plan Model with Walls, Doors, and Floor Slabs

## Application Procedure

1. **Extract Wall Axes**  
   Use `extract_wall_axes` to generate `wall_axes` for wall alignment.  
   *Required for subsequent steps like `split_intersections` and `resolve_door_positions`.*

2. **Split Intersections**  
   Apply `split_intersections` to divide axes at crossings, producing `split_axes`.  
   *Ensures accurate wall network geometry for later steps.*

3. **Weld Endpoints**  
   Use `weld_endpoints` to join coincident endpoints, creating `wall_network`.  
   *Critical for resolving door positions and building wall footprints.*

4. **Build Wall Footprints**  
   Execute `build_wall_footprints` to generate `wall_footprints` from `wall_network`.  
   *Required for tracing room boundaries and defining floor slabs.*

5. **Trace Rooms**  
   Run `trace_rooms` to identify room boundaries (`room_boundaries`).  
   *Necessary for producing floor slabs and validating door positions.*

6. **Resolve Door Positions**  
   Use `resolve_door_positions` to locate door openings in model coordinates.  
   *Requires `wall_network` and `split_axes` (from earlier steps).*

7. **Cut Openings**  
   Apply `cut_openings` to walls (`wall_solids`) using `door_positions` to generate `walls_with_openings`.  
   *Must follow `resolve_door_positions` to ensure accurate cutting.*

8. **Build Floor Slabs**  
   Execute `build_floor_slabs` to create `floor_slabs` from `room_boundaries` and `wall_footprints`.  
   *Requires `room_boundaries` (from `trace_rooms`) and `wall_footprints` (from `build_wall_footprints`).*

9. **Publish**  
   Use `publish` only when all required outputs (`floor_slabs`, `walls_with_openings`, `door_positions`, and `assembled_plan`) are confirmed in `available_outputs`.

---

## Conditional Rules

- **`resolve_door_positions`**:  
  - **Applies only if** `wall_network` (from `weld_endpoints`) and `split_axes` (from `split_intersections`) are present.  
  - **Fails if** `walls_with_openings` is missing, as `cut_openings` cannot proceed without `door_positions`.

- **`cut_openings`**:  
  - **Applies only if** `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`) are available.  
  - **Fails if** `walls_with_openings` is not in `available_outputs`, leading to `publish` rejection.

- **`build_floor_slabs`**:  
  - **Applies only if** `room_boundaries` (from `trace_rooms`) and `wall_footprints` (from `build_wall_footprints`) are confirmed.  
  - **Fails if** `floor_slabs` is missing, as `publish` requires this output.

- **`publish`**:  
  - **Valid only if** all deliverables (`floor_slabs`, `walls_with_openings`, `door_positions`, `assembled_plan`) are in `available_outputs`.  
  - **Fails if** any required artifact is missing, even if other steps were completed.

---

## Unresolved Cases

1. **Calibration Tools (`calibrate_east_sheet`, `calibrate_west_sheet`, `calibrate_mosaic`)**:  
   - The trajectory does not explicitly use these tools, but `metric_mosaic` (from starting stock) may be reused for calibration.  
   - **Uncertain**: Whether calibration is required for final validation, as `assembled_plan` is already in starting stock.

2. **Alternative Sequences**:  
   - Could `split_intersections` be skipped if `wall_axes` are directly used for door resolution?  
   - **Unverified**: The trajectory assumes `split_axes` are necessary for `resolve_door_positions`, but this dependency is not explicitly enforced.

3. **`stitch_sheets` or `calibrate_mosaic`**:  
   - The final `publish` may require reconciling `assembled_plan` with new elements (e.g., `floor_slabs`), but this step is not tested in the trajectory.  
   - **Uncertain**: Whether `stitch_sheets` or `calibrate_mosaic` are needed for coherence between pre-existing and newly generated elements.

4. **`build_floor_slabs` vs. `walls_with_openings`**:  
   - Could `floor_slabs` be derived from `walls_with_openings` without `build_floor_slabs`?  
   - **Unverified**: The trajectory confirms `build_floor_slabs` is required, but this dependency is not explicitly enforced in the rules.

---

## Key Dependencies

- **`resolve_door_positions`** must precede **`cut_openings`**.  
- **`trace_rooms`** must precede **`build_floor_slabs`**.  
- **`weld_endpoints`** and **`split_intersections`** are required to generate `wall_network` and `split_axes` for door resolution.  
- **`assembled_plan`** and **`metric_mosaic`** (from starting stock) are reusable but not mandatory for final validation.

---

## Notes

- **Single-Use Processing**: Repeating completed steps (e.g., `split_intersections` after step 1) voids the candidate.  
- **Failed Submissions**: A rejected `publish` indicates missing artifacts, but does not invalidate earlier steps.  
- **Starting Stock**: `assembled_plan` and `metric_mosaic` are available for reuse but not modified during the workflow.  

This skill ensures all deliverables are generated in the correct order, with dependencies and validation checks to prevent irreversible failures.
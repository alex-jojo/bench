

```markdown
# FP06 Floor-Plan Model Construction Skill

## Application Procedure
1. **Calibrate Mosaic**  
   - Use `calibrate_mosaic` to produce `metric_mosaic` from `assembled_plan` (starting_stock).  
   - *Required if `metric_mosaic` is not present in starting_stock.*

2. **Extract Wall Axes & Split Intersections**  
   - Execute `extract_wall_axes` → `split_intersections` → `weld_endpoints` to generate `wall_network`.  
   - *Critical for resolving geometric conflicts in wall axes.*

3. **Build Wall Footprints & Extrude Walls**  
   - Run `build_wall_footprints` → `extrude_walls` to produce `wall_solids`.  
   - *Required if `wall_solids` are not in starting_stock.*

4. **Resolve Door Positions**  
   - Use `resolve_door_positions` to generate `door_positions` from `wall_solids` and `metric_mosaic`.  
   - *Depends on prior wall network and calibration.*

5. **Cut Openings**  
   - Execute `cut_openings` using `wall_solids` and `door_positions` to create `walls_with_openings`.  
   - *Mandatory for scheduled door openings in walls.*

6. **Trace Rooms**  
   - Run `trace_rooms` to produce `room_boundaries` using `walls_with_openings` and `assembled_plan`.  
   - *Ensures room boundaries align with updated wall configurations.*

7. **Build Floor Slabs**  
   - Use `build_floor_slabs` with `room_boundaries` to generate `floor_slabs`.  
   - *Required for "room floors" in deliverable.*

8. **Publish**  
   - Submit via `publish` only if all outputs (`floor_slabs`, `walls_with_openings`, `room_boundaries`) are confirmed.  
   - *Final step validates completeness of `complete_model`.*

---

## Conditional Rules
- **Calibration Dependency**:  
  - If `assembled_plan` is present, `calibrate_mosaic` is mandatory for subsequent wall operations.  
  - If `metric_mosaic` exists in starting_stock, skip calibration steps.

- **Wall Network Formation**:  
  - `split_intersections` and `weld_endpoints` are required to form `wall_network` for accurate door positioning.  
  - If `wall_network` is already in starting_stock, skip these steps.

- **Door Positioning**:  
  - `resolve_door_positions` must follow `extrude_walls` to ensure `wall_solids` are available.  
  - If `door_positions` are precomputed, this step may be skipped (untested).

- **Floor Slab Construction**:  
  - `build_floor_slabs` requires `room_boundaries` (from `trace_rooms`) and cannot be executed earlier.  
  - If `floor_slabs` are in starting_stock, this step is redundant.

- **Submission Validation**:  
  - `publish` is valid only when all deliverable artifacts (`floor_slabs`, `walls_with_openings`, `room_boundaries`) are confirmed.  
  - Missing any output voids the candidate and ends the order.

---

## Unresolved Cases
1. **Alternative Order for `trace_rooms`**:  
   - Could `trace_rooms` be executed before `cut_openings`?  
   - *Uncertain; trajectory R10 suggests post-opening tracing is standard, but other workflows may exist.*

2. **Deriving `floor_slabs` Without `room_boundaries`**:  
   - Could `build_floor_slabs` use `wall_network` or `metric_mosaic` directly?  
   - *Evidence rules this out; `room_boundaries` is explicitly required per tool definitions.*

3. **Skipping `split_intersections`**:  
   - Is `split_intersections` strictly necessary for `wall_network`?  
   - *Trajectory R05 confirms it is critical, but untested if pre-split axes exist.*

4. **Calibration Redundancy**:  
   - Could `calibrate_east_sheet`/`calibrate_west_sheet` replace `calibrate_mosaic`?  
   - *Untested; `metric_mosaic` is explicitly used in R01 and R05.*

5. **Precomputed Artifacts**:  
   - If `walls_with_openings` or `room_boundaries` are in starting_stock, can steps be skipped?  
   - *Yes, but this depends on instance-specific configurations not validated here.*

---

## Notes
- **Single-Instance Limitation**: This skill is derived from FP06's observed workflows and may not generalize to other instances.  
- **Tool Specificity**: All steps rely on the provided tools; no external operations are assumed.  
- **Error Handling**: Failed submissions (e.g., missing `floor_slabs`) are treated as evidence against the observed case, not universal rules.
```
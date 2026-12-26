

```markdown
# FP11 Task Execution Skill: Floor-Plan Model Assembly

## Application Procedure
To deliver `complete_model` (comprising `floor_slabs` and `walls_with_openings`), follow this sequence:

1. **Stitch and Calibrate Fragments**  
   - If `assembled_plan` is missing, execute `stitch_sheets` after calibrating both `east_metric` and `west_metric` (via `calibrate_east_sheet`/`calibrate_west_sheet` if missing).

2. **Process Wall Geometry**  
   - Extract wall axes (`extract_wall_axes`) → Split intersections (`split_intersections`) → Weld endpoints into `wall_network` (`weld_endpoints`).

3. **Generate Room Boundaries**  
   - Use `trace_rooms` to derive `room_boundaries` from `wall_network`. This is **mandatory** for `build_floor_slabs`.

4. **Build Floor Slabs**  
   - Execute `build_floor_slabs` using `room_boundaries`.

5. **Prepare Wall Solids with Openings**  
   - Generate `wall_footprints` via `build_wall_footprints` → Extrude to `wall_solids` (`extrude_walls`).  
   - Resolve door positions (`resolve_door_positions`) using `wall_solids` → Cut openings (`cut_openings`) to produce `walls_with_openings`.

6. **Final Submission**  
   - Only `publish` when both `floor_slabs` and `walls_with_openings` are confirmed in inventory.

---

## Conditional Rules

### Prerequisites for Key Outputs
- **`floor_slabs`** requires `room_boundaries` (via `trace_rooms`).  
- **`walls_with_openings`** requires `wall_solids` (via `extrude_walls`) and `door_positions` (via `resolve_door_positions`).  
- **`resolve_door_positions`** depends on `wall_solids` (not `wall_axes` or `wall_network` alone).  
- **`stitch_sheets`** is only needed if `assembled_plan` is missing from starting_stock.

### Order Constraints
- **`split_intersections` → `weld_endpoints` → `trace_rooms`** must be executed in this order.  
- **`extrude_walls` must precede `resolve_door_positions`** (to ensure `wall_solids` is available).  
- **`cut_openings` must follow `resolve_door_positions`** (to use `door_positions` for openings).  

### Inventory Validation
- **`publish` is invalid** unless `floor_slabs` and `walls_with_openings` are both in inventory.  
- **Reusing incomplete wall data** (e.g., skipping `split_intersections` or `weld_endpoints`) voids the candidate.

---

## Unresolved Cases

1. **Alternative Paths for Floor Slabs**  
   - Could `floor_slabs` be generated directly from `wall_network` or `room_boundaries` without `trace_rooms`?  
   - *Evidence*: Trajectory R07 failed without `room_boundaries`, but this does not rule out alternative workflows if `room_boundaries` are derived from other sources.

2. **Redundancy of `build_wall_footprints`**  
   - Is `build_wall_footprints` required if `wall_network` is already in starting_stock?  
   - *Evidence*: Trajectory R10 succeeded without `split_intersections`/`weld_endpoints`, but this may not apply to other instances.

3. **Dependency of `resolve_door_positions`**  
   - Does `resolve_door_positions` require `wall_solids` or `walls_with_openings` as prerequisites?  
   - *Evidence*: Trajectory R15 failed due to missing `door_positions`, but no explicit dependency on `wall_solids` was tested.

4. **Calibration Workflows**  
   - Is `calibrate_mosaic` ever required for `assembled_plan`?  
   - *Evidence*: No trajectory confirmed its necessity, but it remains untested.

---

## Notes
- **Work Unit Optimization**: Avoid redundant steps like `build_floor_slabs` if the deliverable is `walls_with_openings`.  
- **Submission Safety**: Always use `inspect` before `publish` to confirm all required outputs are in inventory.  
- **Tool Reuse**: Reuse `assembled_plan`, `split_axes`, and `wall_axes` from starting_stock to minimize calls.
```
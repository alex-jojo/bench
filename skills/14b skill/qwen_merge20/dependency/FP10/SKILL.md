

```markdown
# Complete Model Assembly Skill for FP10

## Application Procedure

To deliver a `complete_model` requiring **room floors** and **walls with scheduled door openings**, follow this sequence:

1. **Calibrate the assembled plan** using `calibrate_mosaic` to establish metric references.
2. **Extract wall axes** via `extract_wall_axes` from the calibrated plan.
3. **Split axes at intersections** using `split_intersections` to refine geometry.
4. **Weld coincident endpoints** into a connected wall network with `weld_endpoints`.
5. **Trace enclosed rooms** to define `room_boundaries` using `trace_rooms`.
6. **Build floor slabs** using `build_floor_slabs` (requires `room_boundaries` and `wall_network`).
7. **Resolve door positions** in model coordinates using `resolve_door_positions` (requires `wall_network`).
8. **Extrude walls** into full-height solids with `extrude_walls` (requires `wall_network`).
9. **Cut scheduled openings** in wall solids using `cut_openings` (requires `wall_solids` and `door_positions`).
10. **Publish** when `floor_slabs` and `walls_with_openings` are confirmed in the inventory.

---

## Conditional Rules

### Required Outputs for Deliverables
- **`floor_slabs`** requires:  
  - `room_boundaries` (from `trace_rooms`)  
  - `wall_network` (from `weld_endpoints`)  
- **`walls_with_openings`** requires:  
  - `wall_solids` (from `extrude_walls`)  
  - `door_positions` (from `resolve_door_positions`)  
- **`complete_model`** requires both `floor_slabs` and `walls_with_openings`.

### Order Constraints
- **`resolve_door_positions`** must execute **after** `wall_network` is confirmed (via `weld_endpoints`).  
- **`cut_openings`** must execute **after** `extrude_walls` and **after** `resolve_door_positions`.  
- **`trace_rooms`** must execute **before** `build_floor_slabs`.  

### Inventory Reuse
- Reuse `assembled_plan`, `wall_network`, and `door_positions` from `starting_stock` if available.  
- Avoid repeating completed operations (e.g., `split_intersections`, `weld_endpoints`) as this voids the candidate.

---

## Unresolved Cases

1. **Fragment Calibration Dependency**  
   - Is `calibrate_east_sheet`/`calibrate_west_sheet` redundant when `calibrate_mosaic` is used?  
   - *Evidence*: Not ruled out, but not tested in trajectories requiring `assembled_plan`.

2. **Alternative Sequences for `walls_with_openings`**  
   - Could `build_wall_footprints` → `cut_openings` bypass `extrude_walls`?  
   - *Evidence*: Trajectory R08 confirms `build_wall_footprints` after `wall_network` caused failure, implying `extrude_walls` is required.

3. **Redundancy of `split_intersections`/`weld_endpoints`**  
   - Could `trace_rooms` or `room_boundaries` substitute for `wall_network` in `build_floor_slabs`?  
   - *Evidence*: Trajectory R06 failed due to missing `room_boundaries`, confirming their necessity.

4. **Calibration Independence**  
   - Is `metric_mosaic` required for `cut_openings` or `resolve_door_positions`?  
   - *Evidence*: Not confirmed; `assembled_plan` and `door_positions` sufficed in R14.

---

## Key Constraints

- **Single-use processing**: Repeating any tool (e.g., `extrude_walls`, `cut_openings`) voids the candidate.  
- **Submission requirement**: `publish` must only be called when `floor_slabs` and `walls_with_openings` are confirmed.  
- **Inventory validation**: Use `inspect` to confirm all prerequisites before executing steps.
```
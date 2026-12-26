

```markdown
# FP07 Floor-Plan Assembly Skill

## Application Procedure

1. **Calibration & Assembly**  
   - If `east_metric`/`west_metric` are in starting_stock, execute `stitch_sheets` to produce `assembled_plan` (required for wall-axis extraction).

2. **Wall Network Preparation**  
   - Run `extract_wall_axes` → `split_intersections` → `weld_endpoints` to generate `wall_network`.  
   - Use `wall_network` to build `wall_footprints` via `build_wall_footprints`.

3. **Room & Floor Dependencies**  
   - Execute `trace_rooms` on `wall_footprints` to obtain `room_boundaries`.  
   - Call `build_floor_slabs` using `room_boundaries` to generate `floor_slabs`.

4. **Door Positioning & Openings**  
   - If `wall_solids` are not in starting_stock:  
     - Run `extrude_walls` on `wall_footprints` to produce `wall_solids`.  
   - Execute `resolve_door_positions` to locate openings and generate `door_positions`.  
   - Call `cut_openings` using `wall_solids` and `door_positions` to produce `walls_with_openings`.

5. **Final Submission**  
   - Use `publish` only when `floor_slabs` and `walls_with_openings` are confirmed in inventory.

---

## Conditional Rules

### Mandatory Sequences
- **`stitch_sheets`** must precede `extract_wall_axes` (unless `assembled_plan` is already in starting_stock).  
- **`split_intersections` → `weld_endpoints` → `build_wall_footprints`** is required for `room_boundaries` (needed for `build_floor_slabs`).  
- **`extrude_walls` → `resolve_door_positions` → `cut_openings`** is mandatory for `walls_with_openings` (unless `wall_solids` are pre-existing in starting_stock).  

### Inventory Checks
- `publish` fails if:  
  - `floor_slabs` is missing (no `room_boundaries` or unexecuted `build_floor_slabs`).  
  - `walls_with_openings` is missing (no `wall_solids` or unexecuted `cut_openings`).  

### Starting Stock Assumptions
- If `assembled_plan`, `wall_solids`, or `room_boundaries` are pre-existing, skip prior steps (e.g., `stitch_sheets`, `extrude_walls`, `trace_rooms`).  
- Reusing `assembled_plan` bypasses `calibrate_east_sheet`/`calibrate_west_sheet` (if already in starting_stock).  

---

## Unresolved Cases

1. **Room Boundary Alternatives**  
   - Unconfirmed: Can `trace_rooms` operate on `wall_network` directly instead of `wall_footprints`?  
   - Unconfirmed: Does `build_floor_slabs` require `room_boundaries` or can it use `wall_network` topology?

2. **Door Positioning Dependencies**  
   - Unconfirmed: Is `resolve_door_positions` dependent on `walls_with_openings` (via `cut_openings`) or can it use `wall_network` alone?

3. **Order Flexibility**  
   - Unconfirmed: Could `resolve_door_positions` and `cut_openings` be reordered?  
   - Unconfirmed: Can `weld_endpoints` be skipped if `wall_axes` are already split?

---

## Constraints

- **Single-use Processing**: Repeating any step (e.g., `extrude_walls`, `stitch_sheets`) voids the candidate.  
- **Resource Limits**: Trajectories using 7+ calls may fail under low work-unit constraints.  
- **Submission Timing**: `publish` must occur **after** all required outputs (`floor_slabs`, `walls_with_openings`) are confirmed in `available_outputs`.
```
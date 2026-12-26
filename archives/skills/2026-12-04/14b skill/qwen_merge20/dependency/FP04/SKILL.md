

```markdown
# FP04 Work Order Execution Skill

## Application Procedure

1. **Preparation Phase**  
   - Ensure `assembled_plan` and `metric_mosaic` are available (from starting_stock).  
   - Execute `extract_wall_axes` → `split_intersections` → `weld_endpoints` to form a `wall_network`.

2. **Room and Floor Generation**  
   - Run `trace_rooms` to produce `room_boundaries`.  
   - Use `build_floor_slabs` to generate `floor_slabs` from `room_boundaries`.

3. **Wall Opening Preparation**  
   - Execute `extrude_walls` to generate `wall_solids` from `wall_network`.  
   - Call `resolve_door_positions` to locate openings in model coordinates (requires `wall_solids`).  
   - Use `cut_openings` to produce `walls_with_openings` (requires both `wall_solids` and `door_positions`).

4. **Final Submission**  
   - Confirm inventory includes `floor_slabs`, `walls_with_openings`, and `door_positions`.  
   - Use `publish` to export the `complete_model` deliverable.

---

## Conditional Rules

- **Calibration Dependency**:  
  - If `assembled_plan` is unaligned, use `calibrate_east_sheet`/`calibrate_west_sheet` before `extract_wall_axes`.  
  - `calibrate_mosaic` is optional if `assembled_plan` is already aligned.

- **Order Constraints**:  
  - `extrude_walls` **must precede** `resolve_door_positions` (repeating `extrude_walls` voids the candidate).  
  - `cut_openings` **must follow** both `extrude_walls` and `resolve_door_positions`.  
  - `build_floor_slabs` **must follow** `trace_rooms` (reusing `wall_network` without `room_boundaries` is invalid).

- **Inventory Requirements**:  
  - `publish` requires all three: `floor_slabs`, `walls_with_openings`, and `door_positions`.  
  - Missing any of these results in submission failure (observed in R04, R07, R13, R15).

---

## Unresolved Cases

- **Alternative Paths**:  
  - Could `floor_slabs` be generated directly from `wall_network` without `trace_rooms`? (Unconfirmed; R07 failed without `room_boundaries`).  
  - Might `cut_openings` bypass `resolve_door_positions` if openings are pre-defined in `wall_solids`? (Untested; R05 suggests it's possible but not validated).

- **Input Dependencies**:  
  - Does `resolve_door_positions` require `metric_mosaic` or `split_axes`? (Unconfirmed; R06 failed without explicit `resolve_door_positions` despite `wall_network`).  
  - Is `stitch_sheets` required if `assembled_plan` is not in starting_stock? (Unresolved; R19 bypassed it with `assembled_plan` already present).

- **Reusability Limits**:  
  - Can `build_wall_footprints` be skipped if `wall_network` suffices for `extrude_walls`? (Unconfirmed; R19 used `wall_network` directly).

---

## Key Constraints

- **Single-Use Processing**: Repeating any tool (e.g., `extrude_walls`, `cut_openings`) voids the candidate.  
- **Inventory Finality**: Once a tool is executed, its output is confirmed and cannot be altered.  
- **Submission Triggers**: `publish` is only valid when all required outputs are confirmed in inventory.
```
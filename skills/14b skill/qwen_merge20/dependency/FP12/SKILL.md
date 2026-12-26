

```markdown
# Synthesized Skill: Complete Floor-Plan Model Assembly Workflow

## Application Procedure
To deliver a complete floor-plan model with rooms, walls, and door openings, follow this sequence:

1. **Preparation**:
   - Confirm `assembled_plan` and `metric_mosaic` are in starting_stock (skip calibration steps if present).
   - If not, execute:  
     `stitch_sheets` → `calibrate_mosaic` → `extract_wall_axes` → `split_intersections` → `weld_endpoints`.

2. **Wall Network & Room Boundaries**:
   - Run `trace_rooms` to generate `room_boundaries` (required for `floor_slabs` and optionally for `resolve_door_positions`).

3. **Wall Construction**:
   - Execute `build_wall_footprints` (if not in starting_stock).
   - Run `extrude_walls` to produce `wall_solids`.

4. **Door Placement**:
   - Invoke `resolve_door_positions` (requires `wall_solids` or `wall_network`).
   - Confirm `door_positions` is in inventory.

5. **Finalize Walls**:
   - Run `cut_openings` (requires `wall_solids` and `door_positions`) to generate `walls_with_openings`.

6. **Floor Slabs**:
   - Execute `build_floor_slabs` (requires `room_boundaries`).

7. **Publication**:
   - Use `publish` only when `walls_with_openings` and `floor_slabs` are confirmed in inventory.

---

## Conditional Rules
### Mandatory Dependencies
- **`cut_openings`** must follow `extrude_walls` and `resolve_door_positions` (trajectory R02, R17).
- **`build_floor_slabs`** requires `room_boundaries` (R08, R15).
- **`resolve_door_positions`** must be explicitly called (R14); it does not auto-generate from `wall_network` or `room_boundaries`.

### Inventory Checks
- `publish` is invalid without:
  - `walls_with_openings` (R02, R04, R17).
  - `floor_slabs` (R04, R08, R16).
- `metric_mosaic` is required for `extract_wall_axes` unless `assembled_plan` is pre-calibrated (R01, R12).

### Flexible Orderings
- `split_intersections` and `weld_endpoints` may be reordered if wall-axis topology is pre-validated (R01).
- `trace_rooms` may bypass `weld_endpoints` if `wall_network` is already in starting_stock (R15, R19).

---

## Unresolved Cases
1. **Room Boundaries for Door Positions**:  
   - Is `room_boundaries` strictly required for `resolve_door_positions`?  
   - *Evidence*: R07 failed without `room_boundaries` but R14 succeeded with `wall_solids` only. Uncertain if `room_boundaries` is optional.

2. **Calibration Bypass**:  
   - Can `calibrate_east_sheet`/`calibrate_west_sheet` replace `calibrate_mosaic` if source sheets are uncalibrated?  
   - *Evidence*: Not tested; R01 used `calibrate_mosaic` but R12 skipped it with pre-existing `metric_mosaic`.

3. **Wall Network vs. Wall Solids**:  
   - Can `wall_network` substitute for `wall_solids` in `cut_openings`?  
   - *Evidence*: R11 failed `cut_openings` without `extrude_walls` (which produces `wall_solids`), but R12 skipped `build_wall_footprints` and used `wall_network`.

4. **Build Wall Footprints Redundancy**:  
   - Is `build_wall_footprints` strictly required for `extrude_walls`?  
   - *Evidence*: R12 skipped it using `wall_network` in starting_stock, but R18 required it explicitly.

---

## Notes
- Repeating a completed step (e.g., re-running `calibrate_mosaic`) voids the candidate (R01).
- Starting_stock may include intermediate outputs (e.g., `wall_network`, `split_axes`) to bypass earlier steps (R12, R19).
- Always verify `door_positions` and `walls_with_openings` are in inventory before `publish` (R02, R17).
```
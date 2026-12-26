

```markdown
# FP07: Complete Model Assembly Workflow

## Application Procedure

To deliver a complete model (`complete_model`) requiring both `floor_slabs` and `walls_with_openings`, follow this sequence:

1. **Stitch Fragments**  
   - Use `stitch_sheets` to assemble the plan (`assembled_plan`) if not present in `starting_stock`.

2. **Process Wall Axes**  
   - Run `extract_wall_axes` → `split_intersections` → `weld_endpoints` to produce `wall_network`.

3. **Generate Room Boundaries**  
   - Use `trace_rooms` on `assembled_plan` and `wall_network` to produce `room_boundaries`.

4. **Build Floor Slabs**  
   - Execute `build_floor_slabs` using `room_boundaries` to produce `floor_slabs`.

5. **Prepare Wall Openings**  
   - Run `build_wall_footprints` to produce `wall_footprints` (prerequisite for `extrude_walls`).  
   - Use `extrude_walls` to generate `wall_solids` from `wall_footprints`.  
   - Execute `resolve_door_positions` to produce `door_positions`.  
   - Run `cut_openings` on `wall_solids` using `door_positions` to produce `walls_with_openings`.

6. **Publish**  
   - Use `publish` only when both `floor_slabs` and `walls_with_openings` are confirmed in `available_outputs`.

---

## Conditional Rules

### Floor Slab Requirements
- `build_floor_slabs` **requires** `room_boundaries` (produced by `trace_rooms`).
- If `assembled_plan` is missing, `stitch_sheets` must be executed first.

### Wall Opening Requirements
- `cut_openings` **requires**:
  - `wall_solids` (produced by `extrude_walls`).
  - `door_positions` (produced by `resolve_door_positions`).
- `extrude_walls` **requires** `wall_footprints` (produced by `build_wall_footprints`).

### Deliverable Conditions
- `publish` **fails** if either `floor_slabs` or `walls_with_openings` is missing.
- `complete_model` is only valid when both components are present in the confirmed inventory.

---

## Unresolved Cases

1. **Optional Steps**  
   - Could `trace_rooms` be skipped if `room_boundaries` are pre-existing in `starting_stock`?  
   - Could `stitch_sheets` be omitted if `assembled_plan` is already available?

2. **Alternative Sequences**  
   - Is `resolve_door_positions` strictly required before `cut_openings`, or could door positions be inferred from `wall_network` alone?  
   - Could `extrude_walls` be bypassed if `wall_solids` are pre-existing in `starting_stock`?

3. **Dependency Conflicts**  
   - Does `trace_rooms` interfere with `cut_openings` if executed after wall solidification? (No evidence confirms or denies this.)

---

## Evidence-Ruled-Out Cases

- **Skipping `trace_rooms`**: Trajectory R08 failed when `floor_slabs` were absent, confirming `room_boundaries` are mandatory.  
- **Reusing `wall_network` for `cut_openings`**: Trajectory R11 failed when `wall_solids` were missing, confirming `extrude_walls` is required.  
- **Publishing without `walls_with_openings`**: Trajectory R02 rejected submission when this output was missing.  
- **Calibration steps**: `calibrate_east_sheet`, `calibrate_west_sheet`, and `calibrate_mosaic` are unnecessary if `assembled_plan`, `east_metric`, and `west_metric` are already in `starting_stock`.
```
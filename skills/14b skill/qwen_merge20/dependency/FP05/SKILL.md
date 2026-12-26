

```markdown
# Floor-Plan Construction and Delivery Skill

## Application Procedure

1. **Initial Inventory Check**  
   Use `inspect` to confirm starting_stock. If `assembled_plan`, `east_metric`, and `west_metric` are present, skip calibration steps. Otherwise, calibrate fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) and stitch (`stitch_sheets`) to produce `assembled_plan`.

2. **Wall Network Preparation**  
   - Extract wall axes (`extract_wall_axes`) → split intersections (`split_intersections`) → weld endpoints (`weld_endpoints`) to form `wall_network`.  
   - If `wall_network` is already in starting_stock, skip these steps.  

3. **Wall Footprints and Solids**  
   - Build wall footprints (`build_wall_footprints`) to generate `wall_footprints`.  
   - Extrude walls (`extrude_walls`) using `wall_footprints` to create `wall_solids`.  

4. **Door Positioning and Openings**  
   - Resolve door positions (`resolve_door_positions`) using `wall_solids` to produce `door_positions`.  
   - Cut openings (`cut_openings`) with `wall_solids` and `door_positions` to generate `walls_with_openings`.  

5. **Floor Slab Construction**  
   - Trace rooms (`trace_rooms`) to derive `room_boundaries`.  
   - Build floor slabs (`build_floor_slabs`) using `room_boundaries` to produce `floor_slabs`.  

6. **Publication**  
   Submit via `publish` only if both `floor_slabs` and `walls_with_openings` are confirmed in available_outputs. If the deliverable is `door_positions`, ensure it is explicitly generated via `resolve_door_positions`.

---

## Conditional Rules

- **Calibration Prerequisite**:  
  If `east_metric` or `west_metric` is missing in starting_stock, execute `calibrate_east_sheet` and `calibrate_west_sheet` before `stitch_sheets`.

- **Wall Network Dependency**:  
  `resolve_door_positions` and `extrude_walls` require `wall_network`. If `wall_network` is absent, complete the sequence: `extract_wall_axes` → `split_intersections` → `weld_endpoints`.

- **Floor Slab Dependency**:  
  `build_floor_slabs` requires `room_boundaries`, which depends on `trace_rooms` and `wall_footprints`. If `wall_footprints` is missing, execute `build_wall_footprints` first.

- **Publication Constraints**:  
  - `complete_model` requires both `floor_slabs` and `walls_with_openings`.  
  - `door_positions` must be explicitly generated via `resolve_door_positions` (cannot bypass wall-network steps).  
  - `walls_with_openings` requires `extrude_walls` and `cut_openings` (no shortcut via `wall_network` alone).

---

## Unresolved Cases

- **Reordering Flexibility**:  
  - Can `split_intersections` and `weld_endpoints` be reordered? (Evidence is inconclusive; trajectory R01/R06 suggest inferred order but no strict enforcement.)  
  - Can `trace_rooms` bypass `build_wall_footprints` if `wall_network` already encloses rooms? (Untested; trajectory R13 shows failure without `room_boundaries` but does not confirm substitution.)

- **Alternative Dependencies**:  
  - Is `metric_mosaic` (via `calibrate_mosaic`) ever required for `complete_model`? (Unconfirmed; trajectory R03/R19 do not test this.)  
  - Could `door_positions` be derived from `assembled_plan` without `resolve_door_positions`? (Ruled out by trajectory R01/R05 but remains unproven in other contexts.)

- **Redundant Steps**:  
  - Are `split_axes` or `wall_axes` from starting_stock sufficient for `extrude_walls`? (Untested; trajectory R07/R12 suggest `wall_network` is a prerequisite but do not confirm independence.)

- **Calibration Redundancy**:  
  - If `assembled_plan` is already in starting_stock, is `stitch_sheets` redundant? (Unresolved; trajectory R06 assumes pre-assembled fragments but does not test skipping `stitch_sheets`.)

---

## Key Constraints

- **Irreversible Failures**: Repeating completed steps (e.g., re-running `extract_wall_axes`) or skipping required dependencies (e.g., omitting `cut_openings` for `walls_with_openings`) voids the candidate and ends the order.  
- **Work Unit Cost**: Each processing step consumes one work unit. Use `inspect` to monitor remaining resources before executing high-cost operations.  
- **Inventory Tracking**: Always verify `available_outputs` before submission. Missing outputs (e.g., `floor_slabs`, `walls_with_openings`) will reject publication even if all prior steps are complete.
```
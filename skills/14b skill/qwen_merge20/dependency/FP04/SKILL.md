

# FP04: Floor-Plan Model Assembly Skill

## Application Procedure

1. **Preparation Phase**  
   - Use `inspect` to confirm starting_stock contains `assembled_plan` and `metric_mosaic`.  
   - If `assembled_plan` is present, skip fragment calibration (`calibrate_east_sheet`, `calibrate_west_sheet`).  
   - If `wall_footprints` is missing, execute `build_wall_footprints` to generate it.

2. **Wall Network Construction**  
   - Run `extract_wall_axes` → `split_intersections` → `weld_endpoints` to produce `wall_network`.  
   - Use `wall_network` as input for `trace_rooms` to generate `room_boundaries`.

3. **Floor Slab Generation**  
   - Execute `build_floor_slabs` **after** `room_boundaries` is confirmed in inventory.  
   - This step is required for deliverables like `floor_slabs` or `complete_model`.

4. **Wall Solids and Openings**  
   - Run `extrude_walls` on `wall_footprints` to generate `wall_solids`.  
   - Execute `resolve_door_positions` to locate openings using `wall_solids` and `room_boundaries`.  
   - Apply `cut_openings` to `wall_solids` with `door_positions` to produce `walls_with_openings`.

5. **Final Submission**  
   - Ensure both `floor_slabs` and `walls_with_openings` are in inventory.  
   - Use `publish` only when all required outputs are confirmed.

---

## Conditional Rules

### Mandatory Dependencies
- **`calibrate_mosaic`** must precede `extract_wall_axes` if `assembled_plan` is not pre-calibrated.  
- **`resolve_door_positions`** is required for `cut_openings` and must be executed **after** `extrude_walls` and **before** `cut_openings`.  
- **`build_floor_slabs`** is mandatory for deliverables requiring `floor_slabs` or `complete_model`.

### Optional Conditions
- If `assembled_plan` and `metric_mosaic` are in starting_stock, skip fragment calibration (`calibrate_east_sheet`, `calibrate_west_sheet`).  
- If `wall_solids` is already in starting_stock, skip `extrude_walls`.  
- If `room_boundaries` is precomputed, skip `trace_rooms`.

---

## Unresolved Cases

1. **Fragment Calibration Alternatives**  
   - Can `calibrate_east_sheet`/`calibrate_west_sheet` substitute for `calibrate_mosaic` if `assembled_plan` is absent?  
   - **Status**: Untested; evidence from R03 suggests `metric_mosaic` may implicitly calibrate `assembled_plan`.

2. **Order Flexibility**  
   - Can `resolve_door_positions` be deferred until after `cut_openings` if door data is derived post-extrusion?  
   - **Status**: Unconfirmed; R17 shows `resolve_door_positions` is required for `cut_openings`.

3. **Redundant Steps**  
   - Is `build_wall_footprints` necessary if `wall_solids` is already in starting_stock?  
   - **Status**: Evidence rules out skipping if `wall_footprints` is missing (R19).

4. **Alternative Output Sources**  
   - Can `floor_slabs` be derived from `room_boundaries` without `build_floor_slabs`?  
   - **Status**: Unvalidated; R04 shows failure without explicit `build_floor_slabs`.

---

## Notes

- Repeating operations (e.g., `extrude_walls`) voids the candidate.  
- Submission fails without both `floor_slabs` and `walls_with_openings` for `complete_model`.  
- All steps must be executed in the specified order to avoid publication rejection.
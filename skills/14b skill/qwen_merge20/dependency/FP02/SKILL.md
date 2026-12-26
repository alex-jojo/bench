

```markdown
# FP02: Floor-Plan Model Assembly and Delivery Skill

## Application Procedure

To deliver a complete floor-plan model (`complete_model`) or its components (`floor_slabs`, `walls_with_openings`, `door_positions`), follow this sequence:

1. **Preparation and Calibration**  
   - If `assembled_plan` and `metric_mosaic` are not in starting_stock:  
     - Use `stitch_sheets` → `calibrate_east_sheet`/`calibrate_west_sheet` → `calibrate_mosaic` to ensure metric alignment.  
   - If `wall_network` is missing:  
     - Execute: `extract_wall_axes` → `split_intersections` → `weld_endpoints` (produces `wall_network`).  

2. **Wall Network and Openings**  
   - To generate `walls_with_openings`:  
     - `build_wall_footprints` (requires `wall_network`) → `extrude_walls` (produces `wall_solids`) → `resolve_door_positions` (requires `wall_solids`, produces `door_positions`) → `cut_openings` (requires `wall_solids` + `door_positions`, produces `walls_with_openings`).  

3. **Floor Slab Generation**  
   - To generate `floor_slabs`:  
     - `trace_rooms` (requires `wall_network`, produces `room_boundaries`) → `build_floor_slabs` (requires `room_boundaries`, produces `floor_slabs`).  

4. **Final Submission**  
   - For `complete_model`: Ensure `floor_slabs` and `walls_with_openings` are in inventory.  
   - For `door_positions`: Ensure `door_positions` is in inventory.  
   - Use `publish` only when all required deliverables are confirmed in `available_outputs`.

---

## Conditional Rules

- **If `assembled_plan` and `metric_mosaic` are present**: Skip calibration steps (R05, R12).  
- **If `wall_network` is in starting_stock**: Skip `extract_wall_axes` → `split_intersections` → `weld_endpoints` (R01, R05).  
- **If `room_boundaries` is in starting_stock**: Skip `trace_rooms` (R11, R12).  
- **If `walls_with_openings` is required but `wall_solids` is missing**: Fail unless `extrude_walls` is executed (R03, R19).  
- **If `door_positions` is required but `wall_network` is missing**: Fail unless `weld_endpoints` is executed (R07, R13).  

---

## Unresolved Cases

- **Calibration Alternatives**:  
  - Unclear if `calibrate_east_sheet`/`calibrate_west_sheet` can substitute for `calibrate_mosaic` if source sheets are unaligned (R01, R10).  

- **Dependency Order Flexibility**:  
  - Whether `resolve_door_positions` can precede `extrude_walls` (R06, R14).  
  - Whether `trace_rooms` can be deferred until after `build_floor_slabs` (R09, R12).  

- **Inventory Inference**:  
  - Whether `floor_slabs` can be inferred from `room_boundaries` without explicit `build_floor_slabs` (R08, R15).  
  - Whether `wall_footprints` can be derived from `wall_network` without `build_wall_footprints` (R14).  

- **Redundant Steps**:  
  - Whether `split_intersections`/`weld_endpoints` are redundant if `wall_network` is already in starting_stock (R12, R17).  

---

## Key Constraints

- **Single-Use Processing**: Repeating any tool (e.g., `extrude_walls`) voids the candidate (R03, R18).  
- **Inventory Validation**: Use `inspect` to confirm all required artifacts before `publish` (R02, R19).  
- **Submission Triggers**:  
  - `publish` is valid only when:  
    - `floor_slabs` is confirmed (for `complete_model`).  
    - `walls_with_openings` is confirmed (for `walls_with_openings`).  
    - `door_positions` is confirmed (for `door-position table`).  

```
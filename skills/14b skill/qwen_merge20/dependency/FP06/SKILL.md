

# FP06 Work Order Skill: Geometric Model Assembly Workflow

## Application Procedure
1. **Initialize from Starting Stock**:  
   - Use `assembled_plan` and `metric_mosaic` (if present) to bypass fragment calibration (`stitch_sheets`, `calibrate_east_sheet`, `calibrate_west_sheet`).
   - Confirm `wall_network` and `wall_axes` are in starting_stock or generate them via:  
     `extract_wall_axes` → `split_intersections` → `weld_endpoints`.

2. **Deliverable-Specific Execution**:
   - **For `walls_with_openings`**:
     - Execute:  
       `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`.
     - Confirm `walls_with_openings` in inventory before submission.
   - **For `floor_slabs`**:
     - Execute:  
       `trace_rooms` (requires `walls_with_openings`) → `build_floor_slabs`.
     - Confirm `floor_slabs` in inventory before submission.
   - **For `complete_model`**:
     - Combine both sequences:  
       `walls_with_openings` + `floor_slabs` must be confirmed in inventory.
     - Use `publish` only when both artifacts are present.

3. **Inventory Validation**:
   - Use `inspect` to verify required outputs (`door_positions`, `walls_with_openings`, `floor_slabs`) are in `available_outputs`.
   - Avoid repeating completed steps (e.g., re-running `extrude_walls` voids the candidate).

---

## Conditional Rules

### **Wall Model Construction (Target: `walls_with_openings`)**  
- **Required Sequence**:  
  `build_wall_footprints` (requires `wall_network`) → `extrude_walls` (produces `wall_solids`) → `resolve_door_positions` (requires `wall_solids`) → `cut_openings` (produces `walls_with_openings`).  
- **Exceptions**:  
  - If `wall_network` is in starting_stock, skip `weld_endpoints` and `split_intersections`.  
  - If `door_positions` is in starting_stock, skip `resolve_door_positions` (but this is untested).

### **Floor Slab Generation (Target: `floor_slabs`)**  
- **Required Sequence**:  
  `trace_rooms` (requires `walls_with_openings`) → `build_floor_slabs`.  
- **Exceptions**:  
  - If `room_boundaries` is in starting_stock, skip `trace_rooms` (untested).  
  - If `wall_footprints` is in starting_stock, it may be a prerequisite for `build_floor_slabs` (unconfirmed).

### **Door Positioning (Target: `door_positions`)**  
- **Required Sequence**:  
  `calibrate_mosaic` (if `assembled_plan` needs calibration) → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `resolve_door_positions`.  
- **Exceptions**:  
  - If `assembled_plan` and `metric_mosaic` are pre-calibrated, skip `calibrate_mosaic` (as in R02).  
  - If `door_positions` is in starting_stock, skip `resolve_door_positions` (untested).

---

## Unresolved Cases

1. **Calibration Alternatives**:  
   - Can `calibrate_east_sheet`/`calibrate_west_sheet` replace `calibrate_mosaic` if fragments are misaligned? (Unconfirmed; R01 and R02 suggest `calibrate_mosaic` is sufficient if `assembled_plan` is present).

2. **Order Flexibility**:  
   - Can `split_intersections` and `weld_endpoints` be reordered if wall topology is already complete? (Unconfirmed; R05 and R11 suggest the listed sequence is valid).

3. **Dependency Ambiguities**:  
   - Is `trace_rooms` required before `build_floor_slabs`? (R12 and R19 confirm this, but R20 implies `walls_with_openings` may be a prerequisite for `trace_rooms`).  
   - Does `build_floor_slabs` require `wall_footprints` or `room_boundaries`? (Unconfirmed; R12 and R19 suggest `room_boundaries` is necessary, but R15 hints at `wall_footprints`).

4. **Publication Constraints**:  
   - Is `complete_model` always required to include both `walls_with_openings` and `floor_slabs`? (R17 confirms this, but no evidence rules out alternative deliverables).

---

## Key Constraints
- **Single-Use Processing**: Repeating any operation (e.g., `extrude_walls`, `resolve_door_positions`) voids the candidate.  
- **Inventory-Driven Execution**: Only use tools whose inputs are confirmed in `available_outputs`.  
- **Submission Triggers**: `publish` is valid only when all deliverable artifacts are confirmed in inventory (e.g., `walls_with_openings` + `floor_slabs` for `complete_model`).
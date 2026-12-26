

```markdown
# Floor-Plan Model Assembly Skill for FP03

## Application Procedure

### Deliverable: `floor_slabs` (Room Floor Slabs)
1. **Calibrate Fragments**: Execute `calibrate_east_sheet` and `calibrate_west_sheet` to produce `east_metric` and `west_metric` (required for `stitch_sheets`).  
2. **Stitch Plan**: Use `stitch_sheets` to combine fragments into `assembled_plan`.  
3. **Process Wall Geometry**:  
   - `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` to generate `wall_network` and `room_boundaries`.  
4. **Build Floor Slabs**: Call `build_floor_slabs` using `room_boundaries`.  
5. **Submit**: Use `publish` only when `floor_slabs` is confirmed in inventory.

### Deliverable: `walls_with_openings` (Walls with Door Openings)
1. **Build Wall Footprints**: Use `build_wall_footprints` to produce `wall_footprints`.  
2. **Extrude Walls**: Run `extrude_walls` to generate `wall_solids`.  
3. **Resolve Door Positions**: Execute `resolve_door_positions` to produce `door_positions`.  
4. **Cut Openings**: Call `cut_openings` using `wall_solids` and `door_positions`.  
5. **Submit**: Use `publish` only when `walls_with_openings` is confirmed in inventory.

### Deliverable: `complete_model` (Both Floors and Walls)
- Combine both workflows:  
  - Follow `floor_slabs` sequence **and** `walls_with_openings` sequence.  
  - Ensure `floor_slabs`, `walls_with_openings`, and `assembled_plan` are in inventory before `publish`.

---

## Conditional Rules

### Prerequisites
- **`stitch_sheets`** requires `east_metric` and `west_metric` in starting_stock.  
- **`extrude_walls`** requires `wall_footprints` (starting_stock or from `build_wall_footprints`).  
- **`resolve_door_positions`** requires `assembled_plan`, `wall_network`, and `room_boundaries` (from prior steps).  

### Inventory Checks
- **`floor_slabs`** depends on `room_boundaries` (from `trace_rooms`).  
- **`walls_with_openings`** depends on `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`).  
- **`complete_model`** requires both `floor_slabs` and `walls_with_openings`.

### Constraints
- Repeating operations (e.g., re-calibrating sheets) **voids the candidate**.  
- **Submission** is invalid if any required output (e.g., `floor_slabs`, `walls_with_openings`) is missing.  
- **Work units** decrement with each processing step; zero work units prevent further processing.

---

## Unresolved Cases

1. **Reordering Wall Processing**:  
   - Could `split_intersections` and `weld_endpoints` be reordered? (Not tested; R01–R02 followed the observed sequence.)  
   - Could `trace_rooms` be deferred until after `extrude_walls`? (Uncertain; R09 and R12 suggest prior wall network processing is required.)

2. **Alternative Paths**:  
   - Is `build_floor_slabs` required for `complete_model`? (R02 failed without it, but untested.)  
   - Could `stitch_sheets` be bypassed if `assembled_plan` is in starting_stock? (Not ruled out; R14 and R18 reused pre-existing `assembled_plan`.)

3. **Dependency Conflicts**:  
   - Does `resolve_door_positions` depend on `wall_solids` (from `extrude_walls`)? (R15 suggests it does, but unconfirmed.)  
   - Could `floor_slabs` be generated directly from `assembled_plan` without `trace_rooms`? (R07 and R10 suggest `room_boundaries` are required.)

---

## Notes
- This skill assumes starting_stock includes `assembled_plan`, `wall_axes`, and `split_axes` where applicable.  
- For `complete_model`, ensure both `floor_slabs` and `walls_with_openings` are confirmed before `publish`.  
- Avoid reusing operations already in starting_stock (e.g., `stitch_sheets` if `assembled_plan` is pre-existing).  
- Trajectory failures (e.g., R02, R07, R17) highlight the necessity of `build_floor_slabs` and `cut_openings` for full deliverables.
```


# Skill: Construct Room Floors and Walls with Scheduled Openings

## Application Procedure

To deliver the **complete_model** (floor slabs + walls with openings), follow this sequence:

1. **Stitch Fragments**  
   - If `assembled_plan` is not in starting_stock:  
     a. Calibrate east and west fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) → produce `east_metric` and `west_metric`  
     b. Stitch fragments (`stitch_sheets`) → produce `assembled_plan`

2. **Extract and Process Wall Geometry**  
   a. Extract wall axes (`extract_wall_axes`) → produce `wall_axes`  
   b. Split intersections (`split_intersections`) → produce `split_axes`  
   c. Weld endpoints (`weld_endpoints`) → produce `wall_network`

3. **Resolve Door Positions**  
   - Use `resolve_door_positions` (requires `wall_network`) → produce `door_positions`

4. **Generate Floor Slabs**  
   a. Trace rooms (`trace_rooms`) → produce `room_boundaries`  
   b. Build floor slabs (`build_floor_slabs`) → produce `floor_slabs`

5. **Construct Walls with Openings**  
   a. Build wall footprints (`build_wall_footprints`) → produce `wall_footprints`  
   b. Extrude walls (`extrude_walls`) → produce `wall_solids`  
   c. Cut openings (`cut_openings`) using `wall_solids` and `door_positions` → produce `walls_with_openings`

6. **Publish**  
   - Only when `floor_slabs` and `walls_with_openings` are confirmed in inventory.

---

## Conditional Rules

### Required Dependencies
- **`floor_slabs`** requires:  
  - `room_boundaries` (from `trace_rooms`)  
  - `wall_network` (from `weld_endpoints`)  

- **`walls_with_openings`** requires:  
  - `wall_solids` (from `extrude_walls`)  
  - `door_positions` (from `resolve_door_positions`)  

- **`resolve_door_positions`** requires:  
  - `wall_network` (from `weld_endpoints`)  
  - `assembled_plan` (from `stitch_sheets` or starting_stock)  

- **`trace_rooms`** requires:  
  - `wall_network` (from `weld_endpoints`)  
  - `assembled_plan` (from `stitch_sheets` or starting_stock)  

- **`extrude_walls`** requires:  
  - `wall_footprints` (from `build_wall_footprints`)  

- **`build_wall_footprints`** requires:  
  - `wall_network` (from `weld_endpoints`)  

---

## Unresolved Cases

1. **Untested Alternatives**  
   - Could `trace_rooms` bypass `weld_endpoints` if `wall_network` is inferred from `split_axes`?  
   - Could `split_intersections` be skipped if wall axes are non-intersecting?  
   - Could `calibrate_mosaic` (on `assembled_plan`) be redundant if `assembled_plan` is already in starting_stock?  

2. **Ruled-Out Possibilities**  
   - Repeating `extrude_walls` or `cut_openings` after outputs are confirmed voids the candidate (per public rules).  
   - Publishing before `floor_slabs` and `walls_with_openings` is invalid (e.g., R03, R08).  
   - Directly using `assembled_plan` or `split_axes` to skip `weld_endpoints` is invalid (R12).  

3. **Ambiguities**  
   - Role of `calibrate_mosaic` in workflows where `assembled_plan` is already present (e.g., R09).  
   - Whether `build_floor_slabs` depends on `metric_mosaic` (untested in R11).  

---

## Notes

- **Inventory Check**: Use `inspect` to confirm prerequisites before proceeding.  
- **Single-Use Processing**: Repeating steps (e.g., re-running `split_intersections` after `weld_endpoints`) voids the candidate.  
- **Starting Stock**: If `assembled_plan`, `wall_network`, or `room_boundaries` are pre-present, skip earlier steps.  

This skill synthesizes validated workflows from 20 trajectories, prioritizing sequences confirmed by successful completions (e.g., R01–R18) while preserving unresolved dependencies and untested alternatives.
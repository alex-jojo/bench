

# Skill: Complete Floor-Plan Model Assembly Workflow

## Application Procedure

To deliver a `complete_model` requiring **room floors** and **walls with scheduled door openings**, follow this sequence:

1. **Calibrate the assembled plan**  
   - Use `calibrate_mosaic` to establish metric alignment (required for all downstream geometry operations).  
   - *Exception*: If `assembled_plan` is already calibrated (e.g., via `stitch_sheets` or pre-aligned source sheets), this step may be skipped.  

2. **Extract and refine wall geometry**  
   - Run `extract_wall_axes` to define structural boundaries.  
   - Execute `split_intersections` to process axes at crossings.  
   - Apply `weld_endpoints` to form a connected `wall_network`.  

3. **Define room boundaries and floors**  
   - Use `trace_rooms` to identify `room_boundaries`.  
   - Execute `build_floor_slabs` using `room_boundaries` as input.  

4. **Construct and modify walls**  
   - Build wall footprints with `build_wall_footprints` (requires `wall_network` from step 2).  
   - Extrude walls into solids via `extrude_walls` (produces `wall_solids`).  
   - Resolve door positions using `resolve_door_positions` (requires `wall_solids` and `door_positions` from starting_stock).  
   - Cut openings in walls with `cut_openings` (requires `wall_solids` and `door_positions`).  

5. **Finalize and submit**  
   - Use `publish` only when **all required outputs** are confirmed in inventory:  
     - `floor_slabs` (from step 3)  
     - `walls_with_openings` (from step 4)  
     - Any additional deliverables specified in the task (e.g., `metric_mosaic`, `assembled_plan`).  

---

## Conditional Rules

### Prerequisites and Dependencies
- **`build_floor_slabs`** requires `room_boundaries` (produced by `trace_rooms`).  
- **`cut_openings`** must follow `extrude_walls` (to generate `wall_solids`) and `resolve_door_positions` (to provide `door_positions`).  
- **`resolve_door_positions`** depends on `wall_solids` (from `extrude_walls`) and `door_positions` (from starting_stock).  
- **`calibrate_mosaic`** is mandatory unless `assembled_plan` is pre-calibrated (e.g., via `stitch_sheets` or `calibrate_east_sheet`/`calibrate_west_sheet`).  

### Inventory Constraints
- **Reused outputs**: `assembled_plan`, `wall_network`, `split_axes`, and `door_positions` from starting_stock may bypass earlier steps if already confirmed.  
- **Single-use operations**: Repeating any tool (e.g., re-running `extrude_walls`) permanently voids the candidate.  

### Submission Triggers
- `publish` is valid **only when** all deliverables are in `available_outputs`.  
- Failed submissions (e.g., missing `walls_with_openings`) confirm incomplete dependency chains.  

---

## Unresolved Cases

1. **Alternative Calibration Paths**  
   - *Untested*: Could `calibrate_east_sheet`/`calibrate_west_sheet` replace `calibrate_mosaic` if source sheets are unaligned?  
   - *Evidence*: `calibrate_mosaic` was used in R01, but its output (`metric_mosaic`) was unused.  

2. **Optional Steps**  
   - *Untested*: Could `split_intersections`/`weld_endpoints` be skipped if `wall_network` is pre-existing in starting_stock?  
   - *Ruled out*: Skipping these steps failed `resolve_door_positions` in R07 and R13.  

3. **Room Boundaries Dependency**  
   - *Untested*: Does `build_floor_slabs` require `wall_solids` or `wall_footprints` in addition to `room_boundaries`?  
   - *Evidence*: R15 failed to generate `floor_slabs` despite `room_boundaries` being present.  

4. **Wall-Opening Workflow Variants**  
   - *Untested*: Could `build_wall_footprints` be omitted if `wall_solids` are pre-existing?  
   - *Ruled out*: R16 failed to generate `walls_with_openings` without `extrude_walls` and `cut_openings`.  

---

## Notes

- **Trajectory Conflicts**: R18 and R19 suggest `resolve_door_positions` must precede `cut_openings`, while R08 implies `extrude_walls` → `resolve_door_positions` → `cut_openings` is valid. Both are compatible if `wall_solids` are available before door positioning.  
- **Inventory Validation**: Always inspect `available_outputs` before submission to confirm all deliverables are present.  
- **Work Unit Efficiency**: Prioritize steps that generate multiple prerequisites (e.g., `weld_endpoints` → `trace_rooms` → `build_floor_slabs`).  

This skill synthesizes 20+ source trajectories, preserving dependencies, unresolved cases, and evidence-based rules.


```markdown
# Skill: Construct Complete Floor-Plan Model with Door Openings and Floor Slabs

## Application Procedure

1. **Inspect Inventory**  
   Use `inspect` to confirm starting_stock includes `assembled_plan`, `east_metric`, `west_metric`, and `wall_network`. If missing, execute `stitch_sheets`, `calibrate_east_sheet`, and `calibrate_west_sheet` to generate required outputs.

2. **Wall Geometry Preparation**  
   - **Extract and Process Axes**:  
     Run `extract_wall_axes` → `split_intersections` → `weld_endpoints` to produce `split_axes` and `wall_network`.  
   - **Build Wall Footprints**:  
     Use `build_wall_footprints` to generate `wall_footprints` from `wall_network`.  

3. **Wall Solids and Openings**  
   - **Extrude Walls**:  
     Execute `extrude_walls` to create `wall_solids` from `wall_footprints`.  
   - **Resolve Door Positions**:  
     Run `resolve_door_positions` to generate `door_positions` (requires `split_axes` and `wall_network`).  
   - **Cut Openings**:  
     Use `cut_openings` with `wall_solids` and `door_positions` to produce `walls_with_openings`.  

4. **Floor Slabs**  
   - **Trace Rooms**:  
     Run `trace_rooms` to generate `room_boundaries` from `wall_network`.  
   - **Build Floor Slabs**:  
     Use `build_floor_slabs` with `room_boundaries` to create `floor_slabs`.  

5. **Publish Deliverable**  
   Submit via `publish` only when `walls_with_openings` and `floor_slabs` are confirmed in available_outputs.

---

## Conditional Rules

- **Calibration**:  
  If `east_metric`/`west_metric` are missing, execute `calibrate_east_sheet` and `calibrate_west_sheet` before `stitch_sheets`.  
- **Reusability**:  
  Reuse existing `assembled_plan`, `wall_network`, or `split_axes` if available in starting_stock; avoid recalculating.  
- **Ordering Constraints**:  
  - `cut_openings` must follow `extrude_walls` and `resolve_door_positions`.  
  - `build_floor_slabs` requires `room_boundaries` (from `trace_rooms`).  
- **Single-Use Processing**:  
  Repeating any step (e.g., `split_intersections`) voids the candidate. Always verify `available_outputs` via `inspect` before proceeding.

---

## Unresolved Cases

- **Alternative Paths**:  
  - Could `split_intersections` or `weld_endpoints` be skipped if input geometry has no intersections?  
  - Is `build_wall_footprints` strictly required if `wall_network` already exists?  
- **Dependency Ambiguity**:  
  - Does `resolve_door_positions` require `wall_solids` (3D) or just `wall_axes` (2D)?  
  - Is `calibrate_mosaic` necessary for `assembled_plan` before publication?  
- **Order Flexibility**:  
  - Can `trace_rooms` be deferred until after `cut_openings`?  
  - Could `floor_slabs` be generated before `walls_with_openings` if room boundaries are independent of wall openings?

---

## Key Observations

- **Publication Failure**:  
  Missing `walls_with_openings` or `floor_slabs` always results in `publication_rejected`.  
- **Critical Sequence**:  
  `extrude_walls` → `resolve_door_positions` → `cut_openings` is mandatory for `walls_with_openings`.  
- **Inventory Validation**:  
  Use `inspect` before reusing prior steps (e.g., `wall_network` from starting_stock) to avoid voiding the candidate.  
- **Context-Specific Rules**:  
  This workflow assumes `assembled_plan` and `wall_network` are available. Other configurations (e.g., missing fragments) may require calibration or stitching steps.
```


```markdown
# FP01 Task Execution Skill: Construct Complete Model with Floor Slabs and Wall Openings

## Application Procedure

1. **Assemble Plan**  
   - If `assembled_plan` is not in starting_stock:  
     a. Calibrate east and west sheets (`calibrate_east_sheet`, `calibrate_west_sheet`) to produce `east_metric` and `west_metric`  
     b. Stitch sheets (`stitch_sheets`) to produce `assembled_plan`  

2. **Process Wall Geometry**  
   a. Extract wall axes (`extract_wall_axes`) → produce `wall_axes`  
   b. Split intersections (`split_intersections`) → produce `split_axes`  
   c. Weld endpoints (`weld_endpoints`) → produce `wall_network`  

3. **Prepare Wall Structure**  
   a. Build wall footprints (`build_wall_footprints`) → produce `wall_footprints`  
   b. Extrude walls (`extrude_walls`) → produce `wall_solids`  

4. **Resolve Door Positions**  
   a. Resolve door positions (`resolve_door_positions`) → produce `door_positions`  

5. **Cut Wall Openings**  
   a. Cut openings (`cut_openings`) → produce `walls_with_openings`  

6. **Generate Floor Slabs**  
   a. Trace rooms (`trace_rooms`) → produce `room_boundaries`  
   b. Build floor slabs (`build_floor_slabs`) → produce `floor_slabs`  

7. **Finalize and Submit**  
   a. Use `inspect` to confirm all required outputs:  
      - `floor_slabs`  
      - `walls_with_openings`  
   b. Publish (`publish`) only when all deliverables are confirmed in inventory  

---

## Conditional Rules

**Precedence Requirements**  
- `extrude_walls` must precede `cut_openings` (required for `wall_solids`)  
- `resolve_door_positions` must precede `cut_openings` (required for `door_positions`)  
- `trace_rooms` must precede `build_floor_slabs` (required for `room_boundaries`)  
- `stitch_sheets` must precede `extract_wall_axes` if `assembled_plan` is not in starting_stock  

**Inventory Dependencies**  
- `walls_with_openings` requires `wall_solids` and `door_positions`  
- `floor_slabs` requires `room_boundaries` (from `trace_rooms`)  
- `door_positions` requires `wall_network` (from `weld_endpoints`)  

**Submission Constraints**  
- `publish` fails unless both `floor_slabs` and `walls_with_openings` are confirmed  
- Repeating completed steps (e.g., re-running `extrude_walls`) voids the candidate  

---

## Unresolved Cases

1. **Alternative Path for Floor Slabs**  
   - Could `floor_slabs` be generated without `trace_rooms` if `room_boundaries` exist in starting_stock?  
   - Evidence: Unconfirmed. Trajectory R06 failed without `trace_rooms`, but no test case confirms an alternative path.  

2. **Door Positioning Dependencies**  
   - Is `wall_network` strictly required for `resolve_door_positions`, or could `assembled_plan` suffice?  
   - Evidence: R13 failed without `resolve_door_positions`, but dependency on `wall_network` is unproven.  

3. **Reordering Wall Processing**  
   - Can `split_intersections` and `weld_endpoints` be reordered if wall network topology is independent of axis splitting?  
   - Evidence: R05 and R14 suggest flexibility, but no definitive test.  

4. **Calibration Workarounds**  
   - If `assembled_plan` is available, is `calibrate_mosaic` required for final calibration?  
   - Evidence: Untested. Trajectories R09 and R10 bypassed it.  

5. **Resource Constraints**  
   - Does the work unit limit (e.g., 12 units in R11) affect sequence execution?  
   - Evidence: No trajectory explicitly tested this.  

---

## Supported Deliverables

- `complete_model`: Requires both `floor_slabs` and `walls_with_openings`  
- `walls_with_openings`: Requires `extrude_walls` → `resolve_door_positions` → `cut_openings`  
- `floor_slabs`: Requires `trace_rooms` → `build_floor_slabs`  
- `door_positions`: Requires `weld_endpoints` → `resolve_door_positions`  

**Note:** All steps must be executed in sequence unless starting_stock explicitly provides required outputs. Reuse of `starting_stock` artifacts is permitted but must be confirmed via `inspect`.
```
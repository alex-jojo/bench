

# Floor-Plan Model Construction Skill  
**Instance: FP03**  
**Target Deliverable:** Complete model with floor slabs, walls with openings, and room boundaries.  

---

## **Application Procedure**  
1. **Calibrate Fragments**  
   - Use `calibrate_east_sheet` (requires `east_metric` in starting_stock) and `calibrate_west_sheet` (requires `west_metric`) to produce `east_metric` and `west_metric`.  
   - Stitch fragments via `stitch_sheets` to generate `assembled_plan`.  

2. **Build Wall Network**  
   - Extract wall axes with `extract_wall_axes` → split intersections with `split_intersections` → weld endpoints with `weld_endpoints` to form `wall_network`.  

3. **Trace Rooms and Build Floors**  
   - Use `trace_rooms` (requires `wall_network`) to produce `room_boundaries`.  
   - Execute `build_floor_slabs` (requires `room_boundaries`) to generate `floor_slabs`.  

4. **Resolve Door Positions**  
   - Use `resolve_door_positions` (requires `assembled_plan`, `wall_network`, and `room_boundaries`) to produce `door_positions`.  

5. **Extrude Walls and Cut Openings**  
   - Use `build_wall_footprints` (requires `assembled_plan`) to generate `wall_footprints` → extrude walls with `extrude_walls` to produce `wall_solids`.  
   - Cut openings with `cut_openings` (requires `wall_solids` and `door_positions`) to generate `walls_with_openings`.  

6. **Publish**  
   - Confirm inventory includes: `assembled_plan`, `floor_slabs`, `walls_with_openings`, `room_boundaries`, and `wall_solids`.  
   - Use `publish` to finalize deliverable.  

---

## **Conditional Rules**  
- **Dependency Precedence**:  
  - `stitch_sheets` must precede `resolve_door_positions` (requires `assembled_plan`).  
  - `weld_endpoints` must occur after `split_intersections` and `extract_wall_axes`.  
  - `build_floor_slabs` requires `room_boundaries` (derived from `trace_rooms`).  
  - `cut_openings` requires `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`).  

- **Inventory Constraints**:  
  - Starting_stock includes `east_metric`, `west_metric`, and `source_sheets`.  
  - `calibrate_mosaic` and `metric_mosaic` are irrelevant for FP03.  
  - Repeating any tool (e.g., `resolve_door_positions`) after its output is generated voids the workflow.  

- **Failure Scenarios**:  
  - Missing `floor_slabs` or `walls_with_openings` at `publish` results in rejection (confirmed in R02, R04, R19).  
  - Omitting `trace_rooms` or `weld_endpoints` blocks `build_floor_slabs` or `resolve_door_positions` (R07, R12).  

---

## **Unresolved Cases**  
1. **Alternative Sequences**:  
   - Could `split_intersections` precede `extract_wall_axes`? Not tested, but trajectory R01 suggests order matters.  
   - Could `cut_openings` use `wall_network` instead of `wall_solids`? R08 rules this out due to 3D geometry requirements.  

2. **Optional Steps**:  
   - `calibrate_east_sheet` and `calibrate_west_sheet` are not explicitly required in R09, but their absence in R09’s trajectory may depend on pre-calibrated inputs.  
   - `build_wall_footprints` is used in R16 but not required for FP03’s success (R18).  

3. **Ambiguity in Dependencies**:  
   - Is `room_boundaries` derived solely from `trace_rooms` (R12) or could it use `wall_solids`? R10’s failure suggests `trace_rooms` is critical.  
   - Could `resolve_door_positions` bypass `room_boundaries`? R03 and R11 confirm it is not.  

4. **Generalization Risks**:  
   - This workflow assumes `source_sheets` and `assembled_plan` are always required. R01’s note on `source_sheets` ambiguity remains.  
   - `build_floor_slabs` is mandatory for FP03 (R02), but its universal necessity is unproven.  

---

## **Final Notes**  
- Follow the sequence strictly to avoid irreversible failures (e.g., missing `walls_with_openings`).  
- Use `inspect` to verify inventory before critical steps like `publish`.  
- This skill applies to FP03’s specific conditions; adapt for other instances based on starting_stock and deliverable requirements.
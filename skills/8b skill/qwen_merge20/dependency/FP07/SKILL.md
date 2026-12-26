

# Floor-Plan Construction and Publication Skill (FP07)  
**Applicability**: For tasks requiring `floor_slabs`, `walls_with_openings`, or `door_positions` as deliverables, given starting stock including `assembled_plan`, `wall_network`, and metric calibrations.  

---

## **Application Procedure**  
1. **Calibration and Assembly**  
   - If `assembled_plan` is not in the inventory:  
     - Execute `stitch_sheets` to create `assembled_plan`.  
     - Calibrate fragments using `calibrate_east_sheet` and `calibrate_west_sheet` (if required).  
   - Skip this step if `assembled_plan` is already available.  

2. **Wall Network Construction**  
   - Execute `extract_wall_axes` to generate `wall_axes`.  
   - Execute `split_intersections` to produce `split_axes`.  
   - Execute `weld_endpoints` to form `wall_network`.  

3. **Wall Footprints and Room Boundaries**  
   - Execute `build_wall_footprints` to generate `wall_footprints`.  
   - If `room_boundaries` is not in the inventory:  
     - Execute `trace_rooms` to produce `room_boundaries`.  

4. **Floor Slabs**  
   - If `floor_slabs` is not in the inventory:  
     - Execute `build_floor_slabs` using `room_boundaries` (requires `room_boundaries` and `wall_footprints`).  

5. **Wall Openings**  
   - If `walls_with_openings` is not in the inventory:  
     - Execute `extrude_walls` to generate `wall_solids`.  
     - Execute `resolve_door_positions` to determine `door_positions` (requires `wall_network`, `wall_footprints`, and `room_boundaries`).  
     - Execute `cut_openings` using `wall_solids` and `door_positions` to produce `walls_with_openings`.  

6. **Publication**  
   - Use `publish` **only if** all required deliverables (`floor_slabs`, `walls_with_openings`, `door_positions`, or `assembled_plan`) are in the inventory.  

---

## **Conditional Rules**  
- **Skip Steps if Dependencies Exist**:  
  - If `wall_footprints` or `room_boundaries` are already present, skip `build_wall_footprints` or `trace_rooms`, respectively.  
  - If `assembled_plan` is in the inventory, skip `stitch_sheets` and calibration steps.  
- **Order Dependencies**:  
  - `extrude_walls` must precede `cut_openings`.  
  - `resolve_door_positions` must occur after `wall_network`, `wall_footprints`, and `room_boundaries` are available.  
  - `build_floor_slabs` requires `room_boundaries` and `wall_footprints`.  
- **Publication Requirements**:  
  - `floor_slabs` is mandatory for publication if the deliverable includes "room floors."  
  - `walls_with_openings` is required for a complete model deliverable.  
  - `door_positions` is required if the deliverable explicitly includes door scheduling.  

---

## **Unresolved Cases**  
1. **Alternative Sequences**:  
   - Could `trace_rooms` or `build_wall_footprints` be reordered without affecting outcomes? Evidence does not confirm or refute this.  
   - Could `walls_with_openings` be generated without `extrude_walls` (e.g., using `wall_footprints` directly)? Not tested.  

2. **Tool Redundancy**:  
   - `stitch_sheets` is optional if `assembled_plan` is pre-existing.  
   - `calibrate_mosaic` or `calibrate_east_sheet` may be unnecessary if metric calibrations are already in starting stock.  

3. **Dependency Conflicts**:  
   - If `room_boundaries` are missing, `build_floor_slabs` fails, but `trace_rooms` may be required for other workflows (e.g., door positioning).  
   - `resolve_door_positions` may depend on `walls_with_openings` (R11) or `wall_network` (R12), but evidence is inconclusive.  

4. **Tool Constraints**:  
   - `build_floor_slabs` is single-use and cannot be reapplied if skipped.  
   - `cut_openings` requires `wall_solids` (from `extrude_walls`) as input, but this is not explicitly validated in all trajectories.  

---

## **Evidence-Based Validations**  
- **Success Cases**:  
  - Trajectory R06 confirms `walls_with_openings` requires `extrude_walls → cut_openings`.  
  - Trajectory R13 validates `build_floor_slabs` depends on `room_boundaries` and `wall_footprints`.  
  - Trajectory R15 demonstrates `floor_slabs` is mandatory for publication.  

- **Failed Cases**:  
  - Trajectory R08 shows missing `floor_slabs` leads to publication rejection.  
  - Trajectory R17 confirms `walls_with_openings` requires `extrude_walls` and `cut_openings`.  

- **Untested Possibilities**:  
  - Could `door_positions` be generated without `walls_with_openings` (R11)?  
  - Could `floor_slabs` be derived from `wall_solids` instead of `room_boundaries` (R15)?  

---

## **Final Notes**  
This skill synthesizes dependencies from FP07 trajectories, prioritizing evidence-based steps while noting unresolved ambiguities. Always verify inventory completeness before publishing, and adjust sequences based on starting stock availability.
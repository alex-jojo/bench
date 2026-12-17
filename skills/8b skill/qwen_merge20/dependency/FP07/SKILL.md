

```markdown
# Floor-Plan Model Construction Skill (FP07)

## Application Procedure
1. **Calibrate Fragments**  
   - If `assembled_plan` is not in the inventory, execute `stitch_sheets` and calibrate fragments using `calibrate_east_sheet` and `calibrate_west_sheet`.  
   - If `assembled_plan` is already present, skip calibration steps.  

2. **Form Wall Network**  
   - Execute `split_intersections` and `weld_endpoints` to create `wall_network` from `wall_axes`.  

3. **Build Wall Footprints**  
   - Use `build_wall_footprints` to generate `wall_footprints` (required for extrusion).  

4. **Extrude Walls**  
   - Run `extrude_walls` to produce `wall_solids` (required for openings and floor slabs).  

5. **Trace Rooms**  
   - Execute `trace_rooms` to generate `room_boundaries` (prerequisite for floor slabs).  

6. **Resolve Door Positions**  
   - Use `resolve_door_positions` after `wall_network`, `room_boundaries`, and `assembled_plan` are available.  

7. **Cut Openings**  
   - Run `cut_openings` using `wall_solids` and `door_positions` to produce `walls_with_openings`.  

8. **Build Floor Slabs**  
   - Execute `build_floor_slabs` after `room_boundaries` is available.  

9. **Publish**  
   - Submit using `publish` only if `floor_slabs`, `walls_with_openings`, and all other required outputs are confirmed in the inventory.  

---

## Conditional Rules
- **Calibration Requirement**:  
  - If `assembled_plan` is missing from the starting stock, calibrate fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) before `stitch_sheets`.  
  - If `assembled_plan` is present, skip calibration steps.  

- **Wall Network Dependency**:  
  - `resolve_door_positions` and `build_floor_slabs` require `wall_network` (from `split_intersections` and `weld_endpoints`).  

- **Extrusion Necessity**:  
  - `cut_openings` and `build_floor_slabs` require `wall_solids` (produced by `extrude_walls`).  
  - If `wall_solids` are absent, `extrude_walls` must be executed before `cut_openings`.  

- **Room Boundaries Prerequisite**:  
  - `build_floor_slabs` and `resolve_door_positions` depend on `room_boundaries` (from `trace_rooms`).  

- **Publication Validation**:  
  - `publish` is only valid if `floor_slabs` and `walls_with_openings` are in the inventory.  

---

## Unresolved Cases
1. **Alternative Calibration Paths**:  
   - If `assembled_plan` is missing, could `calibrate_mosaic` replace fragment-specific calibration (`calibrate_east_sheet`, `calibrate_west_sheet`)?  
   - Uncertain; no evidence confirms or refutes this.  

2. **Extrusion Skipping**:  
   - Could `cut_openings` operate directly on `wall_footprints` without `extrude_walls`?  
   - Evidence rules this out (R04, R09), but untested in cases where `wall_solids` are pre-existing.  

3. **Door Position Derivation**:  
   - Is `resolve_door_positions` the only valid path for door placement, or could `wall_network` or `room_boundaries` suffice?  
   - Trajectory R03 confirms `resolve_door_positions` succeeds with `wall_network`, but other methods remain untested.  

4. **Floor Slab Dependencies**:  
   - Could `build_floor_slabs` bypass `room_boundaries` if `wall_network` or `wall_solids` are used instead?  
   - Trajectory R08 confirms failure without `room_boundaries`, but untested with alternative inputs.  

5. **Tool Redundancy**:  
   - Is `stitch_sheets` necessary if `assembled_plan` is already present?  
   - No evidence rules this out, but R02/R12 suggest it is required for calibration.  

---

## Notes
- All steps are single-use; repeating operations voids the candidate.  
- Failed submissions (e.g., R02, R04) indicate missing outputs, not tool failures.  
- This skill applies to FP07's starting stock (including `assembled_plan`, `wall_network`, and pre-calibrated fragments).  
- Generalization to other instances requires validation of calibration, extrusion, and dependency sequences.  
```
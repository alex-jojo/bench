

# Floor-Plan Completion Skill  
**Applicability**: This skill guides the completion of a floor-plan model requiring `walls_with_openings`, `floor_slabs`, and `complete_model` deliverables. It assumes starting_stock includes `source_sheets`, `east_metric`, `west_metric`, and `assembled_plan` (via `stitch_sheets`).  

---

## **Application Procedure**  
1. **Calibrate Fragments**:  
   - Execute `calibrate_west_sheet` to produce `west_metric` (required for `stitch_sheets`).  
   - If `east_metric` is missing, execute `calibrate_east_sheet`.  

2. **Stitch Sheets**:  
   - Use `stitch_sheets` to combine `east_metric` and `west_metric` into `assembled_plan`.  

3. **Extract and Split Wall Axes**:  
   - Run `extract_wall_axes` to generate `wall_axes`.  
   - Execute `split_intersections` to derive `split_axes` (required for `weld_endpoints`).  

4. **Weld Wall Endpoints**:  
   - Use `weld_endpoints` to create `wall_network` (prerequisite for `resolve_door_positions`).  

5. **Build Wall Footprints**:  
   - Execute `build_wall_footprints` to obtain `wall_footprints` (required for `extrude_walls`).  

6. **Extrude Walls**:  
   - Run `extrude_walls` to generate `wall_solids` (prerequisite for `cut_openings`).  

7. **Resolve Door Positions**:  
   - Use `resolve_door_positions` to map openings using `wall_network` and `door_positions` (required for `cut_openings`).  

8. **Cut Openings**:  
   - Execute `cut_openings` to produce `walls_with_openings` (final wall deliverable).  

9. **Trace Rooms**:  
   - Run `trace_rooms` to identify `room_boundaries` (required for `build_floor_slabs`).  

10. **Build Floor Slabs**:  
    - Use `build_floor_slabs` with `room_boundaries` and `wall_footprints` to generate `floor_slabs` (required for `complete_model`).  

11. **Publish**:  
    - Call `publish` only if all deliverables (`walls_with_openings`, `floor_slabs`, `room_boundaries`) are confirmed in the inventory.  

---

## **Conditional Rules**  
- **Mandatory Steps**:  
  - `stitch_sheets` → `assembled_plan` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `resolve_door_positions` → `cut_openings` (for `walls_with_openings`).  
  - `trace_rooms` → `build_floor_slabs` (for `floor_slabs`).  

- **Dependencies**:  
  - `resolve_door_positions` requires `wall_network` (from `weld_endpoints`).  
  - `cut_openings` requires `wall_solids` (from `extrude_walls`) and `door_positions`.  
  - `build_floor_slabs` requires `room_boundaries` (from `trace_rooms`) and `wall_footprints`.  

- **Publication Trigger**:  
  - `publish` is valid only if `walls_with_openings`, `floor_slabs`, and `room_boundaries` are in the inventory.  

---

## **Unresolved Cases**  
1. **Missing Calibration Fragments**:  
   - If `east_metric` or `west_metric` are absent, calibrating fragments becomes mandatory. However, this step is not explicitly tested in all trajectories.  

2. **Alternative Order for Wall Preparation**:  
   - Could `build_wall_footprints` or `trace_rooms` precede `weld_endpoints`? Trajectory evidence rules this out, as `wall_network` is a prerequisite for `resolve_door_positions`.  

3. **Floor Slab Optional?**  
   - If `floor_slabs` are already in `starting_stock`, they may bypass `build_floor_slabs`. However, trajectory failures (e.g., R03, R13) confirm `floor_slabs` is required for publication in this context.  

4. **Door Position Alternatives**:  
   - Could `cut_openings` be executed without `resolve_door_positions`? Tool descriptions and trajectory failures (e.g., R05, R10) confirm this is invalid.  

5. **Tool Redundancy**:  
   - Could `split_intersections` or `extract_wall_axes` be omitted if `assembled_plan` is already available? Trajectories (e.g., R18) suggest this is not universally valid.  

---

## **Reservations**  
- This skill is context-specific to the instance’s starting_stock and deliverables. Variations in inputs (e.g., pre-existing `floor_slabs`) may alter the workflow.  
- A single trajectory’s success does not confirm universal applicability; alternative workflows or edge cases may exist.  

**Citation**: Validated by trajectories R01–R20, with dependencies confirmed through failed steps (e.g., R03, R10) and successful sequences (e.g., R06, R14).
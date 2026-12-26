

# Floor-Plan Construction Skill: Complete Model Assembly with Door Openings and Floor Slabs

## Application Procedure
1. **Calibrate Mosaic**  
   - Execute `calibrate_mosaic` to establish metric alignment, required before wall geometry processing.  
2. **Extract Wall Axes**  
   - Run `extract_wall_axes` to generate `wall_axes`, necessary for subsequent wall operations.  
3. **Split Axes**  
   - Use `split_intersections` to divide axes at crossings, forming `split_axes`.  
4. **Weld Endpoints**  
   - Perform `weld_endpoints` to create a coherent wall network (`wall_network`).  
5. **Trace Rooms**  
   - Execute `trace_rooms` to identify room boundaries (`room_boundaries`).  
6. **Build Floor Slabs**  
   - Run `build_floor_slabs` using `room_boundaries` to generate `floor_slabs`.  
7. **Resolve Door Positions**  
   - Execute `resolve_door_positions` to determine opening locations, required for `cut_openings`.  
8. **Build Wall Footprints**  
   - Use `build_wall_footprints` to create `wall_footprints` for extrusion.  
9. **Extrude Walls**  
   - Run `extrude_walls` to generate `wall_solids` from footprints.  
10. **Cut Openings**  
    - Execute `cut_openings` using `door_positions` and `wall_solids` to produce `walls_with_openings`.  
11. **Publish**  
    - Use `publish` only when all deliverables (`floor_slabs`, `walls_with_openings`, `assembled_plan`, `metric_mosaic`) are confirmed.  

---

## Conditional Rules
- **Calibration First**: `calibrate_mosaic` must precede `extract_wall_axes` and `split_intersections` to ensure metric alignment.  
- **Wall Network Dependency**: `resolve_door_positions` requires `wall_network` (from `weld_endpoints` and `split_intersections`).  
- **Floor Slab Prerequisite**: `build_floor_slabs` depends on `room_boundaries` from `trace_rooms`.  
- **Openings Sequence**: `cut_openings` must follow `resolve_door_positions` and `extrude_walls` to align openings with wall solids.  
- **Publication Condition**: `publish` is valid only if `floor_slabs`, `walls_with_openings`, and `assembled_plan` are present.  
- **Single-Use Constraint**: Repeating steps or using incomplete inputs (e.g., missing `wall_solids`) voids the candidate.  

---

## Unresolved Cases
1. **Alternative Order for Calibration**:  
   - Could `extract_wall_axes` or `split_intersections` be reordered without `calibrate_mosaic`?  
   - **Uncertain**: The evidence rules this out for this instance, as `metric_mosaic` is a prerequisite for `split_intersections`.  

2. **Wall Footprints Necessity**:  
   - Is `build_wall_footprints` required if `wall_network` is already present?  
   - **Uncertain**: Trajectory R08 voided `build_wall_footprints` but failed to produce `walls_with_openings`, suggesting it may be optional in some cases.  

3. **Floor Slab Dependencies**:  
   - Could `build_floor_slabs` bypass `trace_rooms` if `wall_solids` or `room_boundaries` are available?  
   - **Uncertain**: Trajectory R15 failed due to missing `build_floor_slabs`, implying it is mandatory.  

4. **Door Position Alternatives**:  
   - Could `split_intersections` or `weld_endpoints` indirectly resolve door positions?  
   - **Uncertain**: No tool other than `resolve_door_positions` produces `door_positions`, as confirmed by R07 and R13.  

5. **Cut Openings Timing**:  
   - Is `cut_openings` required before `build_floor_slabs`?  
   - **Uncertain**: Trajectory R09 failed due to missing `walls_with_openings`, but the order of `build_floor_slabs` and `cut_openings` is not explicitly tested.  

---

## Notes
- This skill is validated for the given instance (FP10) and assumes starting stock includes `assembled_plan`, `metric_mosaic`, `source_sheets`, `wall_axes`, and `wall_network`.  
- Conflicts between rules (e.g., `split_intersections` vs. `calibrate_mosaic`) are resolved based on observed dependencies in the trajectories.  
- Missing steps (e.g., omitting `cut_openings`) directly invalidate deliverables, as seen in R02, R06, and R16.  
- The sequence is provisional and may vary for different starting stocks or deliverable requirements.
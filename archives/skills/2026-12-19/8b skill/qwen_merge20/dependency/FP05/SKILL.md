

# Floor-Plan Model Completion Skill (FP05)

## Application Procedure
1. **Assemble Plan**  
   - Use `stitch_sheets` to create `assembled_plan` from `east_metric` and `west_metric`.  
   - Reuse `assembled_plan` for subsequent steps.  

2. **Extract Wall Axes**  
   - Run `extract_wall_axes` on `assembled_plan` to generate `wall_axes`.  

3. **Split Intersections**  
   - Execute `split_intersections` on `wall_axes` to produce `split_axes`.  

4. **Weld Endpoints**  
   - Apply `weld_endpoints` to `split_axes` to form `wall_network`.  

5. **Build Wall Footprints**  
   - Use `build_wall_footprints` with `wall_network` to generate `wall_footprints`.  

6. **Resolve Door Positions**  
   - Run `resolve_door_positions` on `wall_network` to produce `door_positions`.  

7. **Extrude Walls**  
   - Execute `extrude_walls` on `wall_footprints` to create `wall_solids`.  

8. **Cut Openings**  
   - Use `cut_openings` with `door_positions` and `wall_solids` to generate `walls_with_openings`.  

9. **Trace Rooms**  
   - Apply `trace_rooms` on `wall_network` to produce `room_boundaries`.  

10. **Build Floor Slabs**  
    - Use `build_floor_slabs` with `room_boundaries` to create `floor_slabs`.  

11. **Publish**  
    - Submit `floor_slabs`, `walls_with_openings`, and `assembled_plan` via `publish` only if all required outputs are confirmed.  

---

## Conditional Rules
- **Wall Network Dependency**:  
  - `resolve_door_positions` and `cut_openings` require `wall_network` (produced by `weld_endpoints`).  
  - Skipping `weld_endpoints` invalidates subsequent steps (e.g., R01, R05).  

- **Door Position Resolution**:  
  - `resolve_door_positions` must precede `cut_openings` (R04, R06).  
  - `resolve_door_positions` is the sole tool for `door_positions` (R05).  

- **Wall Solids Requirement**:  
  - `cut_openings` depends on `wall_solids` (produced by `extrude_walls`).  
  - Missing `wall_solids` blocks `walls_with_openings` (R19).  

- **Floor Slab Prerequisites**:  
  - `build_floor_slabs` requires `room_boundaries` (from `trace_rooms`).  
  - `trace_rooms` must occur before `build_floor_slabs` (R07, R12).  

- **Complete Model Dependencies**:  
  - `publish` fails without `floor_slabs`, `walls_with_openings`, and `assembled_plan` (R03, R08).  

- **Tool Reuse Constraints**:  
  - Repeating completed tools (e.g., `split_intersections`) voids the candidate (R11).  
  - Intermediate outputs like `wall_network` and `split_axes` are reusable but cannot be reprocessed.  

---

## Unresolved Cases
1. **Alternative Pathways**:  
   - `resolve_door_positions` may not require `wall_network` in all cases (R01 vs. R15).  
   - `build_floor_slabs` might bypass `trace_rooms` if `wall_network` is sufficient (R12 vs. R18).  

2. **Dependency Scope**:  
   - `build_wall_footprints` is required for `extrude_walls` (R14), but its necessity is untested in workflows with pre-existing wall solids.  
   - `calibrate_mosaic` could be a prerequisite for alignment, but its absence is not confirmed (R16).  

3. **Order Flexibility**:  
   - Could `trace_rooms` precede `build_wall_footprints`? Evidence is inconclusive (R12 vs. R18).  
   - Is `split_intersections` redundant if `wall_network` is already available? Uncertain (R14).  

4. **Missing Inputs**:  
   - If `door_positions` were pre-existing, `resolve_door_positions` might be skipped (R06).  
   - Could `walls_with_openings` be generated without `cut_openings`? Not tested (R17).  

---

## Notes
- This skill is validated for FP05’s starting_stock but does not generalize to all scenarios.  
- Conflicts between rules (e.g., R01 vs. R15) are resolved by context-specific conditions.  
- All steps are single-use; repeated operations void the workflow.
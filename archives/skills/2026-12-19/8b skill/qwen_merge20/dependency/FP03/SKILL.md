

```markdown
# Floor-Plan Model Construction Skill (FP03)

## Application Procedure
1. **Calibrate Fragments**: Execute `calibrate_east_sheet` and `calibrate_west_sheet` to produce `east_metric` and `west_metric`.  
2. **Assemble Plan**: Use `stitch_sheets` to create `assembled_plan` from calibrated fragments.  
3. **Extract Wall Axes**: Run `extract_wall_axes` to generate `wall_axes`.  
4. **Split Intersections**: Use `split_intersections` to produce `split_axes`.  
5. **Weld Endpoints**: Execute `weld_endpoints` to form `wall_network`.  
6. **Trace Rooms**: Run `trace_rooms` to generate `room_boundaries`.  
7. **Build Floor Slabs**: Use `build_floor_slabs` with `room_boundaries` to produce `floor_slabs`.  
8. **Resolve Door Positions**: Execute `resolve_door_positions` (requires `assembled_plan`, `wall_network`, and `room_boundaries`) to generate `door_positions`.  
9. **Extrude Walls**: Run `extrude_walls` to create `wall_solids`.  
10. **Cut Openings**: Use `cut_openings` (requires `wall_solids` and `door_positions`) to produce `walls_with_openings`.  
11. **Publish**: Submit using `publish` only when all deliverables (`floor_slabs`, `walls_with_openings`, `room_boundaries`, `assembled_plan`) are confirmed in inventory.

---

## Conditional Rules
- **Calibration Prerequisites**:  
  - `calibrate_east_sheet` and `calibrate_west_sheet` are required to produce `east_metric` and `west_metric` for `stitch_sheets`.  
  - `calibrate_mosaic` is **not** required in this instance (R09).  

- **Wall Network Dependency**:  
  - `weld_endpoints` must precede `trace_rooms` (R12).  
  - `resolve_door_positions` requires `wall_network` (R03).  

- **Floor Slab Requirements**:  
  - `build_floor_slabs` depends on `room_boundaries` (R12).  
  - `floor_slabs` are mandatory for `complete_model` (R02).  

- **Door Positioning**:  
  - `resolve_door_positions` requires `assembled_plan`, `wall_network`, and `room_boundaries` (R03).  
  - `cut_openings` depends on `wall_solids` and `door_positions` (R17).  

- **Extrusion and Openings**:  
  - `extrude_walls` must occur before `cut_openings` (R16).  
  - `build_wall_footprints` is **not** required in this instance (R18).  

- **Publish Conditions**:  
  - `publish` requires all outputs: `floor_slabs`, `walls_with_openings`, `room_boundaries`, and `assembled_plan` (R14).  
  - Repeating completed steps (e.g., `weld_endpoints`) voids the workflow (R04).  

---

## Unresolved Cases
1. **Alternative Sequences**:  
   - `split_intersections` before `extract_wall_axes` may work but is untested (R01).  
   - `trace_rooms` could precede `weld_endpoints` but is not confirmed (R20).  

2. **Optional Steps**:  
   - `calibrate_mosaic` and `build_wall_footprints` are not required in this instance (R09, R18).  
   - `split_intersections` and `wall_axes` may be redundant but are not ruled out (R14).  

3. **Dependency Conflicts**:  
   - `resolve_door_positions` may or may not require `wall_solids` (R17).  
   - `walls_with_openings` could theoretically be derived without `cut_openings` but is not tested (R04).  

4. **Generalization Limitations**:  
   - This workflow is specific to FP03’s starting stock (`east_metric`, `west_metric`, `source_sheets`).  
   - `floor_slabs` may be optional in other instances (R02).  

---

## Key Constraints
- **Single-Use Processing**: Repeating steps (e.g., `weld_endpoints`) voids the workflow.  
- **Inventory Locking**: `publish` requires all deliverables to be in inventory; partial outputs fail.  
- **Tool Specificity**: `cut_openings` requires `wall_solids` and `door_positions`; `resolve_door_positions` cannot be skipped.  
- **Order Sensitivity**: Steps like `trace_rooms` must follow `weld_endpoints` (R12).  

```
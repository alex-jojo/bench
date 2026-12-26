

```markdown
# Skill: Complete Model Assembly Workflow for Floor Slabs and Wall Openings

## Application Procedure
1. **Calibrate Fragments**: Execute `calibrate_east_sheet` and `calibrate_west_sheet` to produce `east_metric` and `west_metric`.  
2. **Stitch Assembled Plan**: Use `stitch_sheets` to generate `assembled_plan` from calibrated fragments.  
3. **Extract Wall Axes**: Run `extract_wall_axes` to derive `wall_axes`.  
4. **Split Intersections**: Apply `split_intersections` to create `split_axes` from `wall_axes`.  
5. **Weld Endpoints**: Use `weld_endpoints` with `split_axes` to form `wall_network`.  
6. **Trace Rooms**: Execute `trace_rooms` on `wall_network` to produce `room_boundaries`.  
7. **Build Floor Slabs**: Call `build_floor_slabs` using `room_boundaries` to generate `floor_slabs`.  
8. **Resolve Door Positions**: Run `resolve_door_positions` after `wall_network` to derive `door_positions`.  
9. **Extrude Walls**: Use `extrude_walls` to create `wall_solids` from `wall_network`.  
10. **Cut Openings**: Apply `cut_openings` with `door_positions` and `wall_solids` to produce `walls_with_openings`.  
11. **Publish**: Submit the final deliverable using `publish` only when all required outputs (`floor_slabs`, `walls_with_openings`, `assembled_plan`) are confirmed in inventory.

---

## Conditional Rules
- **Calibration Prerequisite**: `stitch_sheets` requires both `east_metric` and `west_metric` from prior calibration steps.  
- **Wall Network Dependency**: `weld_endpoints` must follow `split_intersections` to ensure valid `wall_network`.  
- **Room Boundaries Requirement**: `build_floor_slabs` is invalid without `room_boundaries` from `trace_rooms`.  
- **Door Position Sequence**: `resolve_door_positions` must occur after `wall_network` and before `cut_openings`.  
- **Wall Solids Necessity**: `cut_openings` requires `wall_solids` from `extrude_walls` to apply openings.  
- **Publication Validation**: `publish` is only valid when `floor_slabs` and `walls_with_openings` are present in the confirmed inventory.

---

## Unresolved Cases
- **Alternative Calibration Paths**: The role of `calibrate_mosaic` or `metric_mosaic` in replacing fragment calibration is untested.  
- **Wall Network Alternatives**: Could `wall_network` be bypassed by directly using `wall_solids` or `assembled_plan`? Not validated.  
- **Door Position Dependencies**: Whether `resolve_door_positions` requires `walls_with_openings` or `wall_solids` remains unresolved.  
- **Tool Order Flexibility**: Reordering steps like `split_intersections` before `weld_endpoints` may work in some contexts but is unconfirmed.  

---

## Evidence-Ruled Out Cases
- **Missing Floor Slabs**: Omitting `build_floor_slabs` invalidates the `complete_model` deliverable (observed in R02, R07).  
- **Premature Publication**: Publishing without `walls_with_openings` or `floor_slabs` causes rejection (R04, R08).  
- **Irreversible Steps**: Repeating completed processing (e.g., re-calibrating fragments) voids the candidate (R01, R14).  

---

## Supported Cases
- **Confirmed Sequence**: R09, R14, and R20 validate the workflow `extract_wall_axes → split_intersections → weld_endpoints → trace_rooms → build_floor_slabs → resolve_door_positions → extrude_walls → cut_openings → publish`.  
- **Critical Dependencies**:  
  - `floor_slabs` requires `room_boundaries` (R01, R12).  
  - `walls_with_openings` depends on `door_positions` and `wall_solids` (R04, R13).  
  - `resolve_door_positions` necessitates `wall_network` (R03, R06).  

---

## Notes
- This skill assumes starting_stock includes `assembled_plan`, `wall_axes`, and calibrated fragments (`east_metric`, `west_metric`).  
- Resource constraints (work units) are not explicitly tracked, but the workflow uses minimal steps to avoid voiding the candidate.  
- Unresolved cases may require retesting in different configurations (e.g., pre-assembled plans, alternative calibration methods).  
```


```markdown
# FP04 Complete Model Assembly Skill

## Application Procedure
1. **Assemble Plan**: Use `stitch_sheets` to produce `assembled_plan` (required for all subsequent steps).
2. **Calibrate Mosaic**: Execute `calibrate_mosaic` to ensure coordinate alignment (required for `resolve_door_positions`).
3. **Extract Wall Axes**: Run `extract_wall_axes` to generate `wall_axes`.
4. **Split Intersections**: Apply `split_intersections` to create `split_axes`.
5. **Weld Endpoints**: Use `weld_endpoints` to form `wall_network` (required for `trace_rooms`).
6. **Trace Rooms**: Execute `trace_rooms` to produce `room_boundaries`.
7. **Extrude Walls**: Run `extrude_walls` to generate `wall_solids` (required for `cut_openings`).
8. **Resolve Door Positions**: Use `resolve_door_positions` to create `door_positions` (requires `wall_solids` and `assembled_plan`).
9. **Cut Openings**: Apply `cut_openings` to produce `walls_with_openings` (requires `door_positions` and `wall_solids`).
10. **Build Floor Slabs**: Execute `build_floor_slabs` using `room_boundaries` (required for publication).
11. **Publish**: Use `publish` only when all deliverables (`floor_slabs`, `walls_with_openings`, `room_boundaries`, `assembled_plan`) are present.

## Conditional Rules
- **Dependency Chain**:  
  - `resolve_door_positions` must follow `weld_endpoints` (via `split_intersections` and `extract_wall_axes`).  
  - `cut_openings` requires both `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`).  
  - `build_floor_slabs` depends on `room_boundaries` (from `trace_rooms`) and cannot proceed without it.  
  - `publish` is invalid unless `floor_slabs` and `walls_with_openings` are present in the inventory.  

- **Prerequisite Inventory**:  
  - Starting_stock must include `assembled_plan` and `metric_mosaic` (calibration is implicit).  
  - `wall_solids` must be generated via `extrude_walls` before `cut_openings`.  
  - `room_boundaries` must be produced by `trace_rooms` before `build_floor_slabs`.  

- **Failure Conditions**:  
  - Omitting `resolve_door_positions` or `cut_openings` voids `walls_with_openings` (confirmed by R02, R05, R17).  
  - Missing `floor_slabs` invalidates publication (R04, R07, R15).  
  - Executing `cut_openings` before `resolve_door_positions` fails due to missing `door_positions` (R08, R13).  

## Unresolved Cases
- **Alternative Paths**:  
  - Could `trace_rooms` or `build_floor_slabs` operate independently of `weld_endpoints`? Evidence does not confirm or refute this.  
  - Might `calibrate_east_sheet`/`calibrate_west_sheet` replace `calibrate_mosaic`? Untested.  

- **Tool Redundancy**:  
  - Is `split_intersections` or `weld_endpoints` redundant if `wall_network` is pre-existing? Not confirmed.  
  - Could `door_positions` be derived from `wall_axes` or `split_axes` without `resolve_door_positions`? Unverified.  

- **Generalization Limitations**:  
  - This sequence assumes `assembled_plan` and `metric_mosaic` are present. Variations with missing inputs may require adjustments.  
  - The order of `build_floor_slabs` relative to `extrude_walls` is context-dependent (R16).  

## Supported Cases
- **Confirmed Workflow**:  
  - The sequence `stitch_sheets → calibrate_mosaic → extract_wall_axes → split_intersections → weld_endpoints → trace_rooms → extrude_walls → resolve_door_positions → cut_openings → build_floor_slabs → publish` is valid (R01, R03, R14, R16).  
- **Critical Dependencies**:  
  - `walls_with_openings` requires `wall_solids` and `door_positions` (R02, R05, R13).  
  - `floor_slabs` depends on `room_boundaries` (R03, R11, R15).  

## Notes
- **Irreversible Failures**:  
  - Repeating completed steps or using missing inputs voids the candidate (per interface rules).  
- **Resource Constraints**:  
  - Work units are not explicitly tracked in this skill, but all steps are assumed to be within resource limits.  
- **Submission Condition**:  
  - `publish` is only valid when all required deliverables (`floor_slabs`, `walls_with_openings`, `room_boundaries`, `assembled_plan`) are confirmed in the inventory.
```
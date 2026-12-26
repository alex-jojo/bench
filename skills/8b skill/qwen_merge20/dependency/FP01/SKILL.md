

# Floor-Plan Completion Skill for FP01

## Application Procedure
1. **Calibrate Fragments**  
   - Execute `calibrate_east_sheet` and `calibrate_west_sheet` to generate `east_metric` and `west_metric`  
   - Stitch fragments with `stitch_sheets` to produce `assembled_plan`

2. **Extract Wall Network**  
   - Run `extract_wall_axes` and `split_intersections` to create `wall_axes` and `split_axes`  
   - Weld endpoints with `weld_endpoints` to form `wall_network`

3. **Construct Walls**  
   - Build wall footprints with `build_wall_footprints`  
   - Extrude walls to solids using `extrude_walls` (produces `wall_solids`)

4. **Resolve Door Positions**  
   - Use `resolve_door_positions` with `wall_network` to generate `door_positions`

5. **Cut Openings**  
   - Execute `cut_openings` with `door_positions` and `wall_solids` to produce `walls_with_openings`

6. **Trace Rooms and Build Floors**  
   - Trace rooms with `trace_rooms` to derive `room_boundaries`  
   - Build floor slabs using `build_floor_slabs` with `room_boundaries` and `wall_solids`

7. **Finalize and Publish**  
   - Verify inventory contains: `assembled_plan`, `walls_with_openings`, `floor_slabs`, `room_boundaries`, `wall_network`  
   - Use `publish` only when all required outputs are confirmed

---

## Conditional Rules
- **Calibration Dependency**: `calibrate_east_sheet` and `calibrate_west_sheet` must precede `stitch_sheets` (R01, R07, R14)  
- **Network Formation**: `split_intersections` and `weld_endpoints` are prerequisites for `resolve_door_positions` (R16, R18)  
- **Wall Construction Order**: `build_wall_footprints` must precede `extrude_walls` (R09, R10)  
- **Door Positioning**: `resolve_door_positions` requires `wall_network` (R04, R11)  
- **Openings Dependency**: `cut_openings` needs both `door_positions` and `wall_solids` (R04, R17)  
- **Floor Slab Prerequisite**: `build_floor_slabs` is mandatory for publication (R03, R06, R15)  
- **Publication Trigger**: `publish` is valid only when all deliverables (`floor_slabs`, `walls_with_openings`, `room_boundaries`) are present (R08, R12)

---

## Unresolved Cases
- **Alternative Paths**:  
  - Could `cut_openings` proceed without explicit `wall_solids`? Rejected in R04 and R11 (requires `wall_solids`)  
  - Is `calibrate_mosaic` a viable alternative to `stitch_sheets`? Untested (R01, R14)  
  - Can `floor_slabs` be generated without `trace_rooms`? Unconfirmed (R02, R12)  

- **Order Ambiguity**:  
  - Could `resolve_door_positions` precede `extrude_walls`? Rejected in R10 (requires `wall_solids`)  
  - Is `build_wall_footprints` redundant if `assembled_plan` exists? Untested (R14, R18)  

- **Tool Redundancy**:  
  - Are `split_intersections` and `weld_endpoints` always required? Validated in R16 and R18 but not universally confirmed  

---

## Evidence-Based Exceptions
- **Publication Rejection**:  
  - Missing `floor_slabs` or `walls_with_openings` directly invalidates publication (R03, R08, R15)  
  - Omitted `cut_openings` fails even with `door_positions` (R04, R11)  

- **Dependency Validation**:  
  - `resolve_door_positions` requires `wall_network` (R16, R18)  
  - `build_floor_slabs` depends on `room_boundaries` and `wall_solids` (R02, R12)  

---

## Notes
- This skill applies to FP01's specific starting stock (`east_metric`, `west_metric`, `source_sheets`)  
- Steps are validated by trajectories with `process_score` increments and successful publication (R09, R12, R18)  
- No tool is repeated; all operations are single-use (per task rules)  

---  
This skill synthesizes validated sequences while preserving ambiguity around alternative workflows not tested in FP01.
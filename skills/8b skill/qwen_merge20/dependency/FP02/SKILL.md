

```markdown
# Skill: Complete Room Plan Assembly for FP02

## Application Procedure
1. **Calibration (Conditional)**: If `assembled_plan` is missing, execute `calibrate_mosaic` to align fragments.  
2. **Axis Splitting**: Run `split_intersections` on `wall_axes` to resolve geometry conflicts.  
3. **Wall Network**: Use `weld_endpoints` on `split_axes` to create a coherent `wall_network`.  
4. **Wall Footprints**: Execute `build_wall_footprints` to define foundational wall outlines.  
5. **Extrude Walls**: Run `extrude_walls` to generate `wall_solids` (full-height walls).  
6. **Door Positions**: Apply `resolve_door_positions` on `wall_network` to determine opening locations.  
7. **Cut Openings**: Use `cut_openings` with `wall_solids` and `door_positions` to produce `walls_with_openings`.  
8. **Room Boundaries**: Trace rooms via `trace_rooms` to define spatial divisions.  
9. **Floor Slabs**: Build floor slabs using `build_floor_slabs` after `room_boundaries` are traced.  
10. **Publish**: Finalize the deliverable using `publish` only if all required outputs (`assembled_plan`, `walls_with_openings`, `floor_slabs`, `room_boundaries`) are confirmed.  

---

## Conditional Rules
- **Calibration Dependency**:  
  - `calibrate_mosaic` must precede `extract_wall_axes` if `assembled_plan` is absent.  
  - If `assembled_plan` is present, skip calibration.  
- **Wall Network Requirement**:  
  - `resolve_door_positions` and `cut_openings` depend on `wall_network` (produced by `weld_endpoints`).  
- **Order of Operations**:  
  - `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` (required for `walls_with_openings`).  
  - `weld_endpoints` → `trace_rooms` → `build_floor_slabs` (required for room-aligned slabs).  
- **Submission Check**:  
  - `publish` is only valid if `floor_slabs`, `walls_with_openings`, and `room_boundaries` are in the inventory.  

---

## Unresolved Cases
- **Alternative Calibration Paths**:  
  - Could `calibrate_east_sheet` or `calibrate_west_sheet` suffice instead of `calibrate_mosaic`? (Evidence is inconclusive.)  
- **Pre-Alignment for Doors**:  
  - Might `resolve_door_positions` bypass `split_intersections`/`weld_endpoints` if walls are pre-aligned? (Not tested in this instance.)  
- **Floor Slab Dependencies**:  
  - Could `floor_slabs` be derived from `wall_solids` or `metric_mosaic` instead of `build_floor_slabs`? (No tool exists for this.)  
- **Tool Redundancy**:  
  - Are `split_axes` and `wall_axes` both required, or can one suffice? (Depends on starting stock; not tested.)  

---

## Resolved Cases
- **Mandatory Steps**:  
  - `split_intersections`, `weld_endpoints`, `build_wall_footprints`, `extrude_walls`, `resolve_door_positions`, `cut_openings`, `trace_rooms`, and `build_floor_slabs` are all required for the deliverable.  
- **Failure Scenarios**:  
  - Omitting any of these steps results in missing outputs (e.g., `walls_with_openings`, `floor_slabs`) and publication rejection.  
- **Tool Specificity**:  
  - `build_floor_slabs` is the only tool producing `floor_slabs`; no alternative exists.  

---

## Notes
- This skill assumes starting stock includes `assembled_plan`, `metric_mosaic`, `wall_axes`, and `split_axes`.  
- If `assembled_plan` is missing, `calibrate_mosaic` must be executed first.  
- All steps are single-use; repeating any operation voids the workflow.  
- The sequence is validated for FP02 but may require adjustments for other instances.  
```